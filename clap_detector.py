import pyaudio
import numpy as np
import time

# ---- SETTINGS ----
CHUNK = 1024          # How many audio samples we read at once
RATE = 44100          # Audio quality (standard mic rate)
CLAP_THRESHOLD = 200 # How loud a sound must be to count as a clap
MAX_CLAP_GAP = 2      # Max seconds between two claps

def detect_double_clap():
    """
    Listens to microphone and returns True 
    when it detects two claps within 2 seconds
    """

    # Setup the microphone stream
    audio = pyaudio.PyAudio()
    stream = audio.open(
        format=pyaudio.paInt16,  # Audio format
        channels=1,               # Mono microphone
        rate=RATE,                # Sample rate
        input=True,               # We are recording (input)
        frames_per_buffer=CHUNK   # How much to read at once
    )

    print("👂 Waiting for double clap...")

    clap_count = 0        # How many claps heard so far
    last_clap_time = 0    # When was the last clap
    is_clapping = False   # Prevents counting one clap twice

    try:
        while True:
            # Read a small chunk of audio from microphone
            data = stream.read(CHUNK, exception_on_overflow=False)

            # Convert raw audio bytes into numbers we can measure
            audio_data = np.frombuffer(data, dtype=np.int16)

            # Measure the VOLUME of this chunk (how loud it is)
            volume = np.abs(audio_data).mean()

            # Is this sound loud enough to be a clap?
            if volume > CLAP_THRESHOLD:
                if not is_clapping:  # New clap detected!
                    current_time = time.time()

                    # Check if too much time passed since last clap
                    if current_time - last_clap_time > MAX_CLAP_GAP:
                        clap_count = 1  # Reset — start counting again
                    else:
                        clap_count += 1  # Count this clap

                    last_clap_time = current_time
                    is_clapping = True
                    print(f"👏 Clap {clap_count} detected!")

                    # Did we get two claps?
                    if clap_count >= 2:
                        print("✅ Double clap detected!")
                        # Clean up microphone
                        stream.stop_stream()
                        stream.close()
                        audio.terminate()
                        return True  # Tell the program: wake up JARVIS!

            else:
                is_clapping = False  # Sound went quiet — ready for next clap

    except KeyboardInterrupt:
        # User pressed Ctrl+C to stop
        stream.stop_stream()
        stream.close()
        audio.terminate()
        return False


# ---- TEST IT ----
if __name__ == "__main__":
    print("Test mode — clap twice to test!")
    result = detect_double_clap()
    if result:
        print("🎉 JARVIS would wake up now!")