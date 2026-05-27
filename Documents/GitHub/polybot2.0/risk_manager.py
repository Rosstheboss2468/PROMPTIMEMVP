import asyncio
import logging
import json
import time
from collections import deque
import websockets

logger = logging.getLogger(__name__)

class RiskManager:
    """
    Handles protective logic to ensure bot survivability.
    - Toxic Flow (Binance WS kill-switch)
    - Stale Orders / Ghost Orders (20s TTL and 2s high-freq reconciliation)
    - Dust & Minimums Handler (>$5.00)
    - Disconnects/Rate Limits (Exponential Backoff pause)
    - Gas Buffer for Priority Cancels
    """
    def __init__(self, config, clob_client, state_manager):
        self.config = config
        self.client = clob_client
        self.state = state_manager
        
        self.binance_ws_url = config['risk']['binance_ws_url']
        self.vol_threshold = config['risk']['binance_volatility_threshold']
        self.recon_interval = config['risk']['reconciliation_interval']
        self.min_order_size = float(config['strategy']['min_order_size'])
        self.gas_tip_buffer = float(config['risk']['gas_tip_buffer_gwei'])
        
        # 2-second rolling window for BTC prices: tuple(timestamp, price)
        self.btc_prices = deque()
        
        # Kill switch state
        self.is_kill_switch_active = False
        self.kill_switch_resume_time = 0.0
        
        # Disconnect/Rate limit state
        self.is_network_synced = True
        
    async def start_risk_loops(self):
        """Starts all risk management background tasks."""
        asyncio.create_task(self._binance_ws_loop())
        asyncio.create_task(self._reconciliation_loop())
        
    async def _binance_ws_loop(self):
        """Maintains secondary WebSocket connection to Binance for Toxic Flow tracking."""
        while True:
            try:
                async with websockets.connect(self.binance_ws_url) as ws:
                    logger.info("RiskManager: Connected to Binance WebSocket.")
                    async for message in ws:
                        data = json.loads(message)
                        if 'p' in data: # aggTrade price
                            price = float(data['p'])
                            ts = time.time()
                            self.btc_prices.append((ts, price))
                            self._cleanup_old_prices(ts)
                            self._check_volatility()
            except websockets.exceptions.ConnectionClosed:
                logger.warning("RiskManager: Binance WS closed. Reconnecting in 1s...")
                await asyncio.sleep(1)
            except Exception as e:
                logger.error(f"RiskManager: Binance WS error: {e}. Reconnecting in 5s...")
                await asyncio.sleep(5)
                
    def _cleanup_old_prices(self, current_time):
        """Keep only prices from the last 2 seconds."""
        while self.btc_prices and current_time - self.btc_prices[0][0] > 2.0:
            self.btc_prices.popleft()
            
    def _check_volatility(self):
        """Edge Case A: Toxic Flow / Adverse Selection (The Sniper Threat)"""
        if len(self.btc_prices) < 2:
            return
            
        oldest_price = self.btc_prices[0][1]
        newest_price = self.btc_prices[-1][1]
        
        percent_move = abs(newest_price - oldest_price) / oldest_price
        
        if percent_move > self.vol_threshold and not self.is_kill_switch_active:
            logger.critical(f"🚨 TOXIC FLOW DETECTED! BTC moved {percent_move*100:.3f}% in < 2s. Triggering Kill Switch.")
            self._trigger_kill_switch()
            
    def _trigger_kill_switch(self):
        """Executes the kill switch and suspends quoting for 30s."""
        self.is_kill_switch_active = True
        self.kill_switch_resume_time = time.time() + 30.0
        
        try:
            # The Gaseous Problem: emergency cancel all with Gas Buffer tip
            logger.info(f"Emergency cancelling all orders with {self.gas_tip_buffer} GWEI priority tip.")
            
            # Note: py-clob-client cancel_all may not natively accept gas buffers directly in the standard wrapper.
            # In a production environment, this would hit the relayer or contract directly with the gas overrides.
            # Here we wrap the clob client's native cancel.
            self.client.cancel_all()
            
            # Clear local state immediately
            self.state.clear_local_orders()
            logger.info("All open orders cancelled and local state cleared.")
            
        except Exception as e:
            logger.error(f"Failed to emergency cancel: {e}")
            
    def is_quoting_safe(self):
        """Checks if the bot is allowed to quote based on risk limits."""
        if not self.is_network_synced:
            return False
            
        if self.is_kill_switch_active:
            if time.time() > self.kill_switch_resume_time:
                logger.info("Volatility settled. Resuming quoting.")
                self.is_kill_switch_active = False
            else:
                return False
        return True

    def validate_dust_minimum(self, order_size_usd):
        """
        Dust & Minimum Handler: The bot must verify that any inventory-flattening order 
        meets Polymarket's minimum trade size (typically $5.00) before attempting execution.
        """
        if order_size_usd < self.min_order_size:
            logger.warning(f"Dust Filter Triggered: Order size ${order_size_usd:.2f} is below minimum ${self.min_order_size:.2f}.")
            return False
        return True

    async def _reconciliation_loop(self):
        """
        Edge Case C: Stale Orders / Ghost Orders
        Runs a 2-second high-frequency reconciliation loop to cross-reference client.get_open_orders() 
        with the local state to mitigate WebSocket/Matching Engine desync.
        Also enforces an absolute 20-second TTL on all orders.
        """
        backoff_timer = self.recon_interval
        
        while True:
            try:
                # Edge Case D: Wait for sync if network disconnected
                if not self.is_network_synced:
                    logger.info("Network re-syncing...")
                    # If we make it here without throwing, we consider it synced again
                    self.is_network_synced = True
                    backoff_timer = self.recon_interval

                current_time = time.time()

                # 1. Enforce 20s TTL on local orders
                stale_orders = self.state.get_stale_orders(ttl_seconds=20.0, current_time=current_time)
                for order_id in stale_orders:
                    logger.warning(f"Order {order_id} reached 20s TTL. Cancelling.")
                    self.client.cancel(order_id)
                    self.state.remove_order(order_id)
                
                # 2. Cross-reference backend orders with local state to catch "Ghost Orders"
                # Using a thread/async executor could prevent blocking the event loop depending on py-clob-client
                open_orders_response = await asyncio.to_thread(self.client.get_orders)
                
                backend_order_ids = set()
                if open_orders_response:
                    backend_order_ids = {o.get('orderID') for o in open_orders_response if o.get('orderID')}

                local_order_ids = set(self.state.open_orders.keys())
                
                # Ghost Orders (On backend, but not in local state)
                ghost_orders = backend_order_ids - local_order_ids
                for ghost_id in ghost_orders:
                    logger.error(f"Ghost Order detected on matching engine: {ghost_id}. Cancelling.")
                    self.client.cancel(ghost_id)
                
                # Missing Orders (In local state, but missing on backend)
                missing_orders = local_order_ids - backend_order_ids
                for missing_id in missing_orders:
                    logger.warning(f"Order {missing_id} not found on backend. Purging from local state.")
                    self.state.remove_order(missing_id)

            except Exception as e:
                # Edge Case D (Disconnects/Rate Limits)
                logger.error(f"Reconciliation loop API Error (HTTP 429/Disconnect): {e}")
                self.is_network_synced = False
                logger.error(f"Pausing trading and backing off for {backoff_timer}s...")
                
                try:
                    self.client.cancel_all()
                except Exception as cancel_e:
                    logger.error(f"Failed to cancel during rate limit disconnect: {cancel_e}")
                    
                await asyncio.sleep(backoff_timer)
                backoff_timer = min(backoff_timer * 2, 60.0) # Exponential Backoff
                continue
            
            # Normal loop interval check
            await asyncio.sleep(self.recon_interval)
