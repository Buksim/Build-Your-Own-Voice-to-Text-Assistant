# main.py

import sounddevice as sd
from scipy.io.wavfile import write
import speech_recognition as sr
import matplotlib.pyplot as plt
import numpy as np

# =========================
# RECORD AUDIO
# =========================

duration = 5  # seconds
sample_rate = 44100

print("Recording...")

audio = sd.rec(
    int(duration * sample_rate),
    samplerate=sample_rate,
    channels=1,
    dtype='int16'
)

sd.wait()

print("Recording finished.")

# Save audio
write("recording.wav", sample_rate, audio)

# =========================
# SPEECH TO TEXT
# =========================

recognizer = sr.Recognizer()

with sr.AudioFile("recording.wav") as source:
    data = recognizer.record(source)

text = recognizer.recognize_google(data)

print("\n=== SPEECH TEXT ===\n")
print(text)

# =========================
# WAVEFORM VISUALIZATION
# =========================

audio_array = np.squeeze(audio)

plt.plot(audio_array)

plt.title("Audio Waveform")
plt.xlabel("Samples")
plt.ylabel("Amplitude")

plt.show()