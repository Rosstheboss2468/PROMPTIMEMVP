import time
import os
import requests
import logging
from dotenv import load_dotenv

# Setup Logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - Monitor - %(levelname)s - %(message)s')
logger = logging.getLogger("TelegramMonitor")

# Load environment variables
load_dotenv()

TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")
HEALTH_CHECK_FILE = "health_check.txt"
TIMEOUT_SECONDS = 30  # Give the bot 30 seconds of grace before alerting
CHECK_INTERVAL = 10   # Check every 10 seconds

def send_telegram_alert(message: str):
    """Sends a message to the configured Telegram chat."""
    if not TELEGRAM_BOT_TOKEN or not TELEGRAM_CHAT_ID:
        logger.warning("Telegram credentials not found in .env. Cannot send alert!")
        return
        
    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
    payload = {
        "chat_id": TELEGRAM_CHAT_ID,
        "text": message,
        "parse_mode": "Markdown"
    }
    
    try:
        response = requests.post(url, json=payload, timeout=10)
        if response.status_code != 200:
            logger.error(f"Failed to send Telegram message: {response.text}")
        else:
            logger.info("✅ Telegram alert sent successfully.")
    except Exception as e:
        logger.error(f"Network error while sending Telegram alert: {e}")

def monitor_bot_health():
    """Continuously checks the bot's heartbeat file."""
    if not TELEGRAM_BOT_TOKEN or not TELEGRAM_CHAT_ID:
         logger.warning("No TELEGRAM_BOT_TOKEN or TELEGRAM_CHAT_ID provided. Please configure your .env file.")
         logger.warning("The monitor will still run, but alerts will fail to send.")

    logger.info("Started PolyBot Telegram Monitor...")
    send_telegram_alert("🟢 *PolyBot Monitor Started*\nWatching heartbeat on the server.")
    
    is_down = False
    
    while True:
        try:
            if not os.path.exists(HEALTH_CHECK_FILE):
                logger.warning(f"Health check file '{HEALTH_CHECK_FILE}' not found. Waiting...")
            else:
                with open(HEALTH_CHECK_FILE, "r") as f:
                    content = f.read().strip()
                
                if content:
                    last_heartbeat = float(content)
                    time_since_heartbeat = time.time() - last_heartbeat
                    
                    if time_since_heartbeat > TIMEOUT_SECONDS:
                        if not is_down:
                            alert_msg = f"🚨 *URGENT: PolyBot Offline!*\nNo heartbeat detected for {int(time_since_heartbeat)} seconds. The bot may have crashed or stalled!"
                            logger.critical(alert_msg)
                            send_telegram_alert(alert_msg)
                            is_down = True
                    else:
                        if is_down:
                            recovery_msg = "✅ *PolyBot Recovered*\nHeartbeat is active again. Bot is functioning normally."
                            logger.info(recovery_msg)
                            send_telegram_alert(recovery_msg)
                            is_down = False
                            
        except Exception as e:
            logger.error(f"Error reading health check file: {e}")
            
        time.sleep(CHECK_INTERVAL)

if __name__ == "__main__":
    monitor_bot_health()
