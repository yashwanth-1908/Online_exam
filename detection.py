import cv2
import time
import pygame  # For alarm
import logging

# Initialize logging
logging.basicConfig(filename='suspicious_activity.log', level=logging.INFO,
                    format='%(asctime)s - %(message)s')

# Load Haar cascade
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

# Initialize alarm sound
pygame.mixer.init()
pygame.mixer.music.load("alarm.mp3")  # Place an alarm.mp3 in project folder

def run_detection():
    cap = cv2.VideoCapture(0)
    last_alert_time = 0
    alert_cooldown = 10  # seconds

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, 1.3, 5)

        face_count = len(faces)
        for (x, y, w, h) in faces:
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

        if face_count > 1:
            cv2.putText(frame, "Multiple faces detected!", (10, 40), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)
            
            # Log and alert if not recently done
            if time.time() - last_alert_time > alert_cooldown:
                logging.info("Multiple faces detected.")
                pygame.mixer.music.play()
                last_alert_time = time.time()
        else:
            cv2.putText(frame, f"Faces: {face_count}", (10, 40), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)

        cv2.imshow("Face Detection", frame)

        if cv2.waitKey(1) & 0xFF == 27:
            break

    cap.release()
    cv2.destroyAllWindows()
