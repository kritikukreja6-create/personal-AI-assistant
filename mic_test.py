import pyaudio
import numpy as np

CHUNK = 1024
RATE = 44100

audio = pyaudio.PyAudio()
stream = audio.open(
    format=pyaudio.paInt16,
    channels=1,
    rate=RATE,
    input=True,
    frames_per_buffer=CHUNK
)

print("🎤 Watching your microphone levels...")
print("Try: staying silent, talking, and clapping!")
print("Press Ctrl+C to stop\n")

try:
    while True:
        data = stream.read(CHUNK, exception_on_overflow=False)
        audio_data = np.frombuffer(data, dtype=np.int16)
        volume = np.abs(audio_data).mean()
        print(f"Volume level: {volume:.0f}")

except KeyboardInterrupt:
    print("\nStopped!")
    stream.stop_stream()
    stream.close()
    audio.terminate()