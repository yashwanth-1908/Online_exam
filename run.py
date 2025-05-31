import threading as th
import detection
import audio
import gaze
import head_pose

def start_face_detection():
    detection.run_detection()

def start_audio_detection():
    audio.detect_audio()

def start_gaze_tracking():
    gaze.gaze_tracker()

def start_head_pose_estimation():
    head_pose.detect_head_pose()  # You may need to rename to match actual function name

if __name__ == "__main__":
    print("[SYSTEM] Starting Online Exam Malpractice Detection System...")

    # Launch all modules in parallel threads
    threads = [
        th.Thread(target=start_face_detection),
        th.Thread(target=start_audio_detection),
        th.Thread(target=start_gaze_tracking),
        th.Thread(target=start_head_pose_estimation),
    ]

    for t in threads:
        t.start()

    for t in threads:
        t.join()

    print("[SYSTEM] Monitoring ended.")
