import logging
import pygame
import time

# Configure logging to file
logging.basicConfig(
    filename='suspicious_activity.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

# Initialize alarm system 
pygame.mixer.init()
pygame.mixer.music.load("alarm.mp3")  # Ensure this file is in your root folder

# Last alert time to avoid repeated alarms
last_alert_time = 0
ALERT_COOLDOWN = 10  # seconds

def log_event(message, alert=True):
    global last_alert_time
    logging.info(message)
    print(f"[ALERT] {message}")  # Console output for dev/debug

    if alert and time.time() - last_alert_time > ALERT_COOLDOWN:
        try:
            pygame.mixer.music.play()
        except Exception as e:
            print(f"[ERROR] Alarm failed: {e}")
        last_alert_time = time.time()
