import logging
import time

logger = logging.getLogger(__name__)

class MarketMakerStrategy:
    """
    Core strategy logic for Polymarket HFT Bot.
    - Computes Fair Value using Weighted Mid-Price (OBI/Micro-Price).
    - Dynamic Breakeven Analysis (Checks Fee vs Spread).
    - Places post_only limits to capture spread and maker rebates.
    - Implements Inventory Skewing to manage directional risk (bag holding).
    - The Cliff Effect (Ceases quoting strictly before expiry).
    """
    def __init__(self, config, clob_client, state_manager, risk_manager):
        self.config = config
        self.client = clob_client
        self.state = state_manager
        self.risk = risk_manager
        
        # Parameters
        self.target_spread = float(config['strategy']['target_spread'])
        self.base_order_size = float(config['strategy']['base_order_size'])
        self.max_position = float(config['strategy']['max_position_size'])
        self.expiry_cutoff = float(config['strategy']['expiry_cutoff_seconds'])
        
        self.market_id = None
        self.token_yes = None
        self.token_no = None

    def set_market(self, market_id, token_yes, token_no):
        """Updates the strategy to target a new market dynamically."""
        self.market_id = market_id
        self.token_yes = token_yes
        self.token_no = token_no

    def fetch_dynamic_fee(self):
        """
        Dynamic Breakeven Analysis: Fetches current Dynamic Fee before quoting.
        For demonstration, assuming a flat or retrieved 0.5% (0.005) maker/taker fee context.
        In reality, depends on Polymarket fee endpoints.
        """
        return 0.005 # Mocked 0.5% dynamic fee

    def calculate_weighted_mid_price(self, orderbook):
        """
        Micro-Price & Order Book Imbalance (OBI)
        P_w = [(Bid * Q_Ask) + (Ask * Q_Bid)] / [Q_Bid + Q_Ask]
        Provides a truer fair value resistant to sniper pressure compared to simple mid-price.
        """
        bids = orderbook.get('bids', [])
        asks = orderbook.get('asks', [])
        
        if not bids or not asks:
            return None
            
        top_bid = float(bids[0]['price'])
        q_bid = float(bids[0]['size'])
        
        top_ask = float(asks[0]['price'])
        q_ask = float(asks[0]['size'])
        
        if (q_bid + q_ask) == 0:
            return None
            
        p_w = ((top_bid * q_ask) + (top_ask * q_bid)) / (q_bid + q_ask)
        return p_w

    async def run_quoting_cycle(self):
        """
        Main continuous Cancel-and-Replace execution sequence.
        Triggered when orderbook data changes.
        """
        # 1. Edge Case: Validations & Risk Checks (Toxic Flow, Sync)
        if not self.risk.is_quoting_safe():
            logger.debug("Strategy: Risk Manager prevents quoting.")
            return

        # 2. The Cliff Effect (Expiry): Stop quoting if close to resolution
        market_info = self.state.get_market_info(self.market_id)
        if market_info:
            time_to_expiry = market_info.get('expiry_ts', float('inf')) - time.time()
            if time_to_expiry < self.expiry_cutoff:
                logger.warning(f"Strategy: Expiry Cliff Reached ({time_to_expiry:.1f}s left). Ceasing quoting to avoid binary risk.")
                try:
                    self.client.cancel_all()
                    self.state.clear_local_orders()
                except Exception as e:
                    logger.error(f"Error cancelling orders during Expiry Cliff: {e}")
                return

        # 3. Dynamic Breakeven Analysis
        current_fee = self.fetch_dynamic_fee()
        effective_spread = self.target_spread - current_fee
        
        if effective_spread <= 0:
            logger.warning(f"Strategy: Effective Spread <= 0 (Spread: {self.target_spread:.3f}, Fee: {current_fee:.3f}). Entering Observation Mode.")
            try:
                self.client.cancel_all()
                self.state.clear_local_orders()
            except Exception as e:
                logger.error(f"Error cancelling orders during Observation Mode: {e}")
            return

        # 4. Fair Value Calculation (Weighted Mid-Price)
        yes_book = self.state.get_orderbook(self.token_yes)
        # Assuming we track YES orderbook primarily, as NO is perfectly correlated (Price_NO = 1 - Price_YES)
        
        p_w = self.calculate_weighted_mid_price(yes_book)
        if p_w is None:
            logger.debug("Strategy: Insufficient orderbook depth for Weighted Mid-Price.")
            return
            
        # 5. Inventory Skewing (Edge Case B)
        yes_inventory = self.state.get_inventory(self.token_yes)
        no_inventory = self.state.get_inventory(self.token_no) 
        # Net inventory in terms of YES direction bias
        net_yes_bias = yes_inventory - no_inventory 
        
        ask_skew = 0.0
        bid_skew = 0.0
        
        # If we hold too much YES, we want to bid lower (stop buying) and ask lower (sell aggressively)
        if net_yes_bias > self.max_position:
            logger.info(f"Inventory Skew Active: Net YES bias {net_yes_bias} (Max: {self.max_position}). Lowering quoting tiers.")
            bid_skew = -0.01 
            ask_skew = -0.01 
        # Vice-versa if we hold too much NO (equivalent to short YES)
        elif net_yes_bias < -self.max_position:
            logger.info(f"Inventory Skew Active: Net NO bias {-net_yes_bias} (Max: {self.max_position}). Raising quoting tiers.")
            bid_skew = 0.01 
            ask_skew = 0.01 

        # Calculate Quoting Tiers
        buy_price = p_w - (effective_spread / 2) + bid_skew
        sell_price = p_w + (effective_spread / 2) + ask_skew
        
        # Clamp prices strictly between Polymarket bounds
        buy_price = max(0.01, min(buy_price, 0.99))
        sell_price = max(0.01, min(sell_price, 0.99))

        # Determine limits with Minimum Dust Handler checks
        buy_size, buy_passes_dust = self._calculate_size(buy_price)
        sell_size, sell_passes_dust = self._calculate_size(sell_price)

        # 6. Execution Loop: Cancel old and Replace with new Post-Only orders
        try:
            self.client.cancel_all()
            self.state.clear_local_orders()
        except Exception as e:
            logger.error(f"Execution Error: Failed to cancel old orders: {e}")
            return # Don't place new ones if we can't cancel the old ones
            
        if buy_passes_dust:
            try:
                logger.info(f"Quoting YES BID: {buy_size:.2f} shares @ ${buy_price:.3f}")
                self._place_post_only_order(self.token_yes, 'BUY', buy_price, buy_size)
            except Exception as e:
                logger.error(f"Error placing YES BID: {e}")
                
        if sell_passes_dust:
            try:
                logger.info(f"Quoting YES ASK: {sell_size:.2f} shares @ ${sell_price:.3f}")
                self._place_post_only_order(self.token_yes, 'SELL', sell_price, sell_size)
            except Exception as e:
                logger.error(f"Error placing YES ASK: {e}")

    def _calculate_size(self, price_level):
        """
        Determines size in shares based on USDC base size.
        Verifies against Dust Minimums handler.
        """
        if price_level <= 0:
            return 0.0, False
            
        size_shares = self.base_order_size / price_level
        value_usd = size_shares * price_level
        
        passes_dust = self.risk.validate_dust_minimum(value_usd)
        return size_shares, passes_dust

    def _place_post_only_order(self, token, side, price, size):
        """
        Constructs and dispatches the order ensuring TAKER FEES ARE NEVER PAID.
        """
        # Py-clob-client handles order generation logic
        order_args = self.client.create_order(
            token_id=token,
            price=round(price, 3), # Round to legitimate tick sizes
            size=round(size, 2),
            side=side,
            fee_rate_bps=0 # Strictly Maker, 0bps assumption
        )
        
        # Extract dictionary payload and strictly add `post_only` 
        order_payload = order_args.dict() if hasattr(order_args, 'dict') else order_args
        
        # Execute API call. Different PyClobClient versions take post_only differently.
        # Standard implementation explicitly injects or uses client kwarg.
        resp = self.client.post_order(order_payload, post_only=True)
        
        if resp and isinstance(resp, dict) and resp.get('orderID'):
            # Valid execution, log to local state.
            self.state.add_order(resp['orderID'], {
                'id': resp['orderID'],
                'token': token,
                'side': side,
                'price': price,
                'size': size,
                'timestamp': time.time()
            })
