import pyaudio
import numpy as np
import logger

# Audio configuration
CHUNK = 1024
FORMAT = pyaudio.paInt16
CHANNELS = 1
RATE = 44100
THRESHOLD = 3000  # You may need to tune this for your mic/environment

def detect_audio():
    p = pyaudio.PyAudio()

    stream = p.open(format=FORMAT,
                    channels=CHANNELS,
                    rate=RATE,
                    input=True,
                    frames_per_buffer=CHUNK)

    print("[INFO] Audio monitoring started...")

    while True:
        data = stream.read(CHUNK, exception_on_overflow=False)
        audio_data = np.frombuffer(data, dtype=np.int16)
        volume = np.linalg.norm(audio_data)

        if volume > THRESHOLD:
            logger.log_event(f"Loud sound detected (volume: {int(volume)}). Possible verbal communication.")

    stream.stop_stream()
    stream.close()
    p.terminate()
