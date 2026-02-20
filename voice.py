import sounddevice as sd
import numpy as np
import whisper

SAMPLE_RATE = 16000
DURATION = 5  # seconds

model = whisper.load_model("base")
  # lightweight model


def record_audio():
    print("[Jarvis] Listening... Speak now.")

    audio = sd.rec(
        int(DURATION * SAMPLE_RATE),
        samplerate=SAMPLE_RATE,
        channels=1,
        dtype="float32"
    )

    sd.wait()

    print("[Jarvis] Processing speech...")

    audio = np.squeeze(audio)

    result = model.transcribe(
        audio,
        language="en",
        fp16=False
    )

    return result["text"].strip()

