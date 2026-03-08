import sounddevice as sd
import queue
import json
from vosk import Model, KaldiRecognizer
import os
import sys
import pyautogui as pgi  
# from PIL import Image
import io
import base64

# Function to get model path correctly for EXE or script mode
def get_model():
    if getattr(sys, 'frozen', False):
        base_path = sys._MEIPASS  # 
    else:
        base_path = os.path.abspath(".")
    model_path = os.path.join(base_path, "models", "vosk-model-en-in-0.5")
    return Model(model_path)

# Audio queue
q = queue.Queue()

# Load the model properly
model = get_model()

# Create recognizer
rec = KaldiRecognizer(model, 16000)
# Callback to collect audio
def callback(indata, frames, time, status):
    q.put(bytes(indata))

# Main function to get speech
def get_speech_from_vosk():
    with sd.RawInputStream(samplerate=16000, blocksize=8000, dtype='int16',
                        channels=1, callback=callback):
        print("Say something...")
        while True:
            data = q.get()
            if rec.AcceptWaveform(data):
                result = json.loads(rec.Result())
                text = result.get("text", "")
                if text:
                    print("You said:", text)
                    return text
                
def screenshot_base64():
    img = pgi.screenshot() # takes 100 millisec to take a screenshot
    byte_arr = io.BytesIO()
    img.save(byte_arr, format='PNG')
    # Get the bytes value and base64 encode it
    encoded_img = base64.b64encode(byte_arr.getvalue()).decode('utf-8')
    return encoded_img  # Return the base64 string

