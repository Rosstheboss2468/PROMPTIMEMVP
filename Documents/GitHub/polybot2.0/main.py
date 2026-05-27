import asyncio
import logging
import yaml
import time
import json
import os
import websockets
from dotenv import load_dotenv
from py_clob_client.client import ClobClient
from risk_manager import RiskManager
from strategy import MarketMakerStrategy
from find_btc_markets import find_next_btc_15m_market

load_dotenv()

# Setup Logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger("PolyBot")

def load_config(path="config.yaml"):
    try:
        with open(path, "r") as f:
            return yaml.safe_load(f)
    except Exception as e:
        logger.error(f"Failed to load {path}: {e}")
        exit(1)

class StateManager:
    """In-memory replica of orderbook, inventory, and open orders."""
    def __init__(self):
        self.orderbooks = {}
        self.inventory = {}
        self.open_orders = {}
        self.markets = {} # Stores expiry_ts etc.
        
    def get_orderbook(self, token_id):
        return self.orderbooks.get(token_id, {'bids': [], 'asks': []})
        
    def set_orderbook(self, token_id, bids, asks):
        self.orderbooks[token_id] = {'bids': bids, 'asks': asks}
        
    def get_inventory(self, token_id):
        return self.inventory.get(token_id, 0.0)
        
    def get_stale_orders(self, ttl_seconds, current_time):
        return [
            order_id for order_id, order in self.open_orders.items()
            if current_time - order['timestamp'] > ttl_seconds
        ]
        
    def add_order(self, order_id, order_data):
        self.open_orders[order_id] = order_data
        
    def remove_order(self, order_id):
        self.open_orders.pop(order_id, None)
        
    def clear_local_orders(self):
        self.open_orders.clear()
        
    def get_market_info(self, market_id):
        return self.markets.get(market_id, {})

class PolyBot:
    def __init__(self, config):
        self.config = config
        
        # Init py-clob-client
        # API exact initialization may depend on the active py-clob-client version (e.g., L2 Signature format)
        self.client = ClobClient(
            host=config['polymarket']['host'],
            key=os.getenv("POLYMARKET_PRIVATE_KEY"),
            funder=os.getenv("POLYMARKET_FUNDER"),
            chain_id=config['polymarket']['chain_id']
        )
        self.client.set_api_creds(self.client.create_or_derive_api_creds())
        
        self.state = StateManager()
        self.risk_manager = RiskManager(config, self.client, self.state)
        self.strategy = MarketMakerStrategy(config, self.client, self.state, self.risk_manager)
        
        # Tokens to track (Set dynamically per market)
        self.token_yes = None
        self.token_no = None
        self.market_id = None
        self.clob_ws_url = config['polymarket']['ws_host']

    async def _polymarket_ws_loop(self):
        """Connects to Polymarket CLOB WebSocket to stream async orderbooks."""
        backoff = 1.0
        while True:
            try:
                async with websockets.connect(self.clob_ws_url) as ws:
                    logger.info("Connected to Polymarket WebSocket.")
                    backoff = 1.0 # Reset backoff
                    
                    # Subscribe to Target Market Orderbook
                    sub_message = {
                        "assets_ids": [self.token_yes, self.token_no],
                        "type": "market"
                    }
                    await ws.send(json.dumps(sub_message))
                    
                    async for message in ws:
                        data = json.loads(message)
                        
                        if isinstance(data, list):
                            events = data
                        else:
                            events = [data]
                            
                        for item in events:
                            if item.get('event') == 'book':
                                # Full Orderbook update or delta
                                token = item.get('asset_id')
                                bids = item.get('bids', [])
                                asks = item.get('asks', [])
                                
                                # Replace local state book
                                self.state.set_orderbook(token, bids, asks)
                                
                                # Trigger quoting cycle asynchronously on every book update
                                asyncio.create_task(self.strategy.run_quoting_cycle())
                            
            except Exception as e:
                logger.error(f"Polymarket WS Error: {e}. Reconnecting in {backoff}s...")
                self.risk_manager.is_network_synced = False
                await asyncio.sleep(backoff)
                # Exponential Backoff capped at 1 minute
                backoff = min(backoff * 2, 60.0)

    async def _heartbeat_watchdog(self):
        """The Heartbeat Monitor: Protects against silent process hangs by writing a physical timestamp file."""
        while True:
            try:
                with open("health_check.txt", "w") as f:
                    f.write(str(time.time()))
            except Exception as e:
                logger.error(f"Watchdog failed to write: {e}")
            await asyncio.sleep(1.0) # Tick every second

    async def start(self):
        logger.info("Booting PolyBot Asynchronous Engine...")
        
        # Start watchdog
        asyncio.create_task(self._heartbeat_watchdog())
        
        # Start Risk Loops (Binance WS, Reconciliation)
        # These run continuously globally across markets.
        await self.risk_manager.start_risk_loops()
        
        cutoff = float(self.config['strategy'].get('expiry_cutoff_seconds', 30))
        
        while True:
            # 1. Discover Active Market
            market_info = await asyncio.to_thread(find_next_btc_15m_market)
            if not market_info:
                logger.warning("No active 15m BTC market found. Waiting 30s...")
                await asyncio.sleep(30)
                continue
                
            logger.info("=========================================")
            logger.info(f"🚀 Targeting New Market: {market_info.slug}")
            logger.info(f"   Question: {market_info.question}")
            logger.info(f"   Time Left: {round(market_info.seconds_until_resolution/60, 2)} mins")
            logger.info("=========================================")
            
            # 2. Setup Config
            self.market_id = market_info.condition_id
            self.token_yes = market_info.yes_token_id
            self.token_no = market_info.no_token_id
            
            self.state.markets[self.market_id] = {'expiry_ts': market_info.end_date.timestamp()}
            self.strategy.set_market(self.market_id, self.token_yes, self.token_no)
            
            # 3. Start Orderbook WebSocket
            ws_task = asyncio.create_task(self._polymarket_ws_loop())
            
            # 4. Monitor Loop
            while True:
                time_remaining = self.state.markets[self.market_id]['expiry_ts'] - time.time()
                if time_remaining <= cutoff:
                    logger.info(f"Market Expiry Cutoff reached ({time_remaining:.1f}s left <= {cutoff}s). Halting quoting...")
                    break
                await asyncio.sleep(1)
                
            # 5. Cleanup for next market
            logger.info("Canceling market-specific tasks (WebSocket)...")
            ws_task.cancel()
            try:
                await ws_task
            except asyncio.CancelledError:
                pass
                
            try:
                logger.info("Cancelling all open orders...")
                await asyncio.to_thread(self.client.cancel_all)
            except Exception as e:
                logger.error(f"Failed to cancel orders on cleanup: {e}")
                
            self.state.clear_local_orders()
            logger.info("Awaiting next market cycle...")
            await asyncio.sleep(5)

if __name__ == "__main__":
    config = load_config()
    bot = PolyBot(config)
    
    try:
        logger.info("Starting execution. Press Ctrl+C to exit.")
        asyncio.run(bot.start())
    except KeyboardInterrupt:
        logger.warning("KeyboardInterrupt caught. Shutting down PolyBot gracefully...")
        # Graceful shutdown cancels remaining orders
        try:
            bot.client.cancel_all()
            logger.info("All open orders cleanly cancelled upon shutdown.")
        except Exception as e:
            logger.error(f"Failed to cancel orders on shutdown: {e}")
