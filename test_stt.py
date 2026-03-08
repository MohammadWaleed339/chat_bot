import nemo.collections.asr as nemo_asr
import sounddevice as sd
import numpy as np

import torch

# Load a smaller pretrained ASR model
asr_model = nemo_asr.models.EncDecCTCModelBPE.from_pretrained(
    model_name="stt_en_citrinet_256"
)
# asr_model = asr_model.to(torch.device("cuda"))

samplerate = 16000
duration = 10  # seconds

def main():
    print(f"🎤 Recording {duration} seconds of audio...")
    audio = sd.rec(int(duration * samplerate), samplerate=samplerate,
                   channels=1, dtype="float32")
    sd.wait()  # wait until recording is finished

    # Flatten audio to 1-D array
    full_audio = audio.squeeze()

    print("Transcribing...")
    result = asr_model.transcribe([full_audio])[0]
    text = result.text if hasattr(result, "text") else str(result)
    print("\nFinal transcription:\n", text)

if __name__ == "__main__":
    main()