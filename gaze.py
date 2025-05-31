import cv2
import dlib
import pygame
import logger
from scipy.spatial import distance

# Load models
detector = dlib.get_frontal_face_detector()
predictor = dlib.shape_predictor("shape_predictor_68_face_landmarks.dat")

# Alarm setup
pygame.mixer.init()
pygame.mixer.music.load("alarm.mp3")

def midpoint(p1, p2):
    return int((p1.x + p2.x) / 2), int((p1.y + p2.y) / 2)

def get_gaze_direction(landmarks, frame_width, frame_height):
    left_eye = [landmarks.part(i) for i in range(36, 42)]
    right_eye = [landmarks.part(i) for i in range(42, 48)]

    left_center = midpoint(left_eye[0], left_eye[3])
    right_center = midpoint(right_eye[0], right_eye[3])
    eye_center = ((left_center[0] + right_center[0]) // 2, (left_center[1] + right_center[1]) // 2)

    x, y = eye_center

    margin_x = frame_width // 10
    margin_y = frame_height // 10

    if x < frame_width // 2 - margin_x:
        return "Looking Left"
    elif x > frame_width // 2 + margin_x:
        return "Looking Right"
    elif y < frame_height // 2 - margin_y:
        return "Looking Up"
    elif y > frame_height // 2 + margin_y:
        return "Looking Down"
    else:
        return "Looking Center"

def play_alarm():
    if not pygame.mixer.music.get_busy():
        pygame.mixer.music.play()

def gaze_tracker():
    cap = cv2.VideoCapture(0)
    while True:
        ret, frame = cap.read()
        if not ret:
            break

        frame_height, frame_width = frame.shape[:2]
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = detector(gray)

        if len(faces) > 1:
            # Multiple faces detected
            for face in faces:
                x1, y1, x2, y2 = face.left(), face.top(), face.right(), face.bottom()
                cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 0, 255), 2)
            cv2.putText(frame, "Multiple Faces Detected", (10, 60), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)
            logger.log_event("[Face Alert] Multiple faces detected")
            play_alarm()
        elif len(faces) == 1:
            face = faces[0]
            landmarks = predictor(gray, face)
            gaze = get_gaze_direction(landmarks, frame_width, frame_height)

            if gaze == "Looking Center":
                color = (0, 255, 0)  # Green
            else:
                color = (0, 0, 255)  # Red
                logger.log_event(f"[Gaze Alert] {gaze}")
                play_alarm()

            # Draw face rectangle and text
            x1, y1, x2, y2 = face.left(), face.top(), face.right(), face.bottom()
            cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2)
            cv2.putText(frame, f'Gaze: {gaze}', (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.8, color, 2)

        cv2.imshow("Gaze Detection", frame)
        if cv2.waitKey(1) == 27:  # ESC key
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    gaze_tracker()
