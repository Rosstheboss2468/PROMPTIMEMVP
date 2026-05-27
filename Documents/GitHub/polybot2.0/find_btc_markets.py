"""
market_finder.py
----------------
Discovers the active BTC 15-minute market on Polymarket using the Gamma
events API.

API notes (verified 2026-02-25):
  - BTC 15-minute event slugs follow the pattern: btc-updown-15m-<unix_ts>
  - We fetch all active events and filter by the slug prefix "btc-updown-15m-".
  - We derive the 15-minute window from the slug's unix timestamp.
"""

import time
import json
import requests
from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Optional

# ---------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------

GAMMA_HOST = "https://gamma-api.polymarket.com"
BTC_15M_SLUG_PREFIX = "btc-updown-15m-"
MAX_EVENTS = 100
MIN_SECONDS_REMAINING = 30

@dataclass
class MarketInfo:
    """Everything the strategy needs about one BTC 15m market."""
    slug: str
    condition_id: str
    yes_token_id: str
    no_token_id: str
    end_date: datetime
    seconds_until_resolution: float
    question: str

def get_current_15m_window():
    """Calculates the Unix timestamp for the start of the current 15m block."""
    now_ts = int(time.time())
    # 900 seconds = 15 minutes
    return (now_ts // 900) * 900

def parse_market_data(event: dict, market: dict) -> Optional[MarketInfo]:
    """Helper to safely parse market JSON into MarketInfo dataclass."""
    raw_tokens = market.get("clobTokenIds", [])
    if isinstance(raw_tokens, str):
        try:
            token_ids = json.loads(raw_tokens)
        except Exception:
            token_ids = []
    else:
        token_ids = raw_tokens
        
    if len(token_ids) < 2:
        return None
        
    slug = event.get("slug", market.get("slug", ""))
    
    end_date_str = event.get("endDate", "")
    if end_date_str:
        end_date = datetime.fromisoformat(end_date_str.replace("Z", "+00:00"))
    else:
        try:
            resolution_ts = int(slug.split("-")[-1])
            end_date = datetime.fromtimestamp(resolution_ts, tz=timezone.utc)
        except (ValueError, IndexError):
            return None

    seconds_until_resolution = end_date.timestamp() - time.time()
    
    return MarketInfo(
        slug=slug,
        condition_id=market.get("conditionId", ""),
        yes_token_id=token_ids[0],
        no_token_id=token_ids[1],
        end_date=end_date,
        seconds_until_resolution=seconds_until_resolution,
        question=market.get("question", event.get("title", ""))
    )

def find_next_btc_15m_market() -> Optional[MarketInfo]:
    """
    Return the single best BTC 15-minute market to trade right now.
    Utilizes dual-track discovery to bypass API sync lag.
    """
    # ---------------------------------------------------------
    # METHOD 1: Predictive Slug (Fastest: Bypasses Search Index)
    # ---------------------------------------------------------
    now_ts = int(time.time())
    window_start = (now_ts // 900) * 900
    window_end = window_start + 900
    
    # Some periods use start time, some use end time. Test both.
    predicted_slugs = [
        f"btc-updown-15m-{window_end}",
        f"btc-updown-15m-{window_start}"
    ]
    
    for predicted_slug in predicted_slugs:
        try:
            resp = requests.get(f"{GAMMA_HOST}/events/slug/{predicted_slug}", timeout=5)
            if resp.status_code == 200:
                event = resp.json()
                markets = event.get('markets', [])
                if markets:
                    market_info = parse_market_data(event, markets[0])
                    if market_info and market_info.seconds_until_resolution > MIN_SECONDS_REMAINING:
                        print(f"[MarketFinder] ✅ Predictor Found Market: {predicted_slug}")
                        return market_info
        except Exception:
            pass

    # ---------------------------------------------------------
    # METHOD 2: Tag Discovery (Fallback)
    # ---------------------------------------------------------
    TAG_ID = 10192  # BTC 15m Series
    try:
        params = {"active": "true", "closed": "false", "tag_id": TAG_ID}
        resp = requests.get(f"{GAMMA_HOST}/events", params=params, timeout=5)
        if resp.status_code == 200:
            events = resp.json()
            if events:
                event = events[0]
                markets = event.get('markets', [])
                if markets:
                    market_info = parse_market_data(event, markets[0])
                    if market_info and market_info.seconds_until_resolution > MIN_SECONDS_REMAINING:
                        print(f"[MarketFinder] ✅ Tag-Discovery Found Market: {event.get('slug')}")
                        return market_info
    except Exception as e:
        print(f"[MarketFinder] Tag method failed: {e}")

    # ---------------------------------------------------------
    # METHOD 3: Classic Prefix Scan (Failsafe)
    # ---------------------------------------------------------
    url = f"{GAMMA_HOST}/events"
    params = {
        "active": "true",
        "closed": "false",
        "limit": MAX_EVENTS,
        "order": "startDate",
        "ascending": "false",
    }
    
    try:
        resp = requests.get(url, params=params, timeout=10)
        resp.raise_for_status()
        all_events = resp.json()
    except Exception as e:
        print(f"[MarketFinder] Classic API Error: {e}")
        return None

    valid_markets = []
    for event in all_events:
        if not event.get("slug", "").startswith(BTC_15M_SLUG_PREFIX):
            continue
            
        markets = event.get("markets", [])
        if not markets:
            continue
            
        market_info = parse_market_data(event, markets[0])
        if market_info and market_info.seconds_until_resolution > MIN_SECONDS_REMAINING:
            valid_markets.append(market_info)

    if not valid_markets:
        return None

    valid_markets.sort(key=lambda x: x.seconds_until_resolution, reverse=True)
    print(f"[MarketFinder] ✅ Classic Scope Found Market: {valid_markets[0].slug}")
    return valid_markets[0]

if __name__ == "__main__":
    print("=" * 60)
    print("BTC 15-minute market discovery test (Dual-Track)")
    print("=" * 60)
    
    m = find_next_btc_15m_market()
    if m:
        print(f"✅ Found Active Market: {m.slug}")
        print(f"   Question: {m.question}")
        print(f"   Time Left: {round(m.seconds_until_resolution/60, 2)} mins")
    else:
        print("❌ No active 15m BTC market found in the current window.")
