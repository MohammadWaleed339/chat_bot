
# import nemo.collections.asr as nemo_asr
# import numpy as np
# import pyaudio
# import torch
# import os

# print(f"CUDA status: {torch.cuda.is_available()}")

# class NeMoASR:
#     def __init__(self, local_model_path=r"C:\Users\moham\.vscode\projects\chat_bot\models\fastconformer_streaming.nemo"):
#         # 1. Use the local path to skip downloading and authentication
#         if not os.path.exists(local_model_path):
#             print(f"❌ Error: Local model file not found at {local_model_path}")
#             # Fallback to pretrained if local is missing (requires internet/auth)
#             model_name = "nvidia/canary-qwen-2.5b"
#             self.asr_model = nemo_asr.models.ASRModel.from_pretrained(model_name=model_name)
#         else:
#             print(f"🚀 Restoring model from local file: {local_model_path}...")
#             # This is the 'Seconds-Fast' method
#             self.asr_model = nemo_asr.models.ASRModel.restore_from(local_model_path)

#         # 2. Setup Device
#         self.device = 'cuda' if torch.cuda.is_available() else 'cpu'
#         self.asr_model.to(self.device)
#         self.asr_model.eval()

#         # 3. Audio Configuration
#         self.RATE = 16000
#         self.CHUNK = 1600  # 100ms chunks
#         self.p = pyaudio.PyAudio()
        
#         try:
#             self.stream = self.p.open(
#                 format=pyaudio.paInt16,
#                 channels=1,
#                 rate=self.RATE,
#                 input=True,
#                 frames_per_buffer=self.CHUNK
#             )
#         except Exception as e:
#             print("❌ Error initializing audio stream:", e)
#             raise e

#     def listen(self):
#         print("\n🎤 Bot is listening... (Speak now)")
#         frames = []
#         for _ in range(0, int(self.RATE / self.CHUNK * 2.5)):
#             data = self.stream.read(self.CHUNK)
#             frames.append(data)
            
#         print("🧠 Transcribing...")
#         audio_data = np.frombuffer(b''.join(frames), dtype=np.int16).astype(np.float32) / 32768.0

#         with torch.no_grad():
#             # NeMo returns a list of results
#             results = self.asr_model.transcribe([audio_data], verbose=False)
            
#             # The result is likely a list containing a list of Hypothesis objects
#             # We need to dig into the first item and grab the .text attribute
#             if isinstance(results[0], list):
#                 # result[0] is the list of hypotheses for the first audio file
#                 prediction = results[0][0]
#             else:
#                 prediction = results[0]

#             # If it's a Hypothesis object, get the text attribute. 
#             # Otherwise, assume it's already a string.
#             if hasattr(prediction, 'text'):
#                 return prediction.text
#             return str(prediction)

# def speech_text():
#     asr = NeMoASR(local_model_path=r"C:\Users\moham\.vscode\projects\chat_bot\models\fastconformer_streaming.nemo")
    
#     try:
#         while True:
#             result_text = asr.listen()
#             # result_text is now a clean string
#             print(f"👉 You said: {result_text}")
            
#             if not result_text:
#                 continue

#             if "stop" in result_text.lower() or "exit" in result_text.lower():
#                 print("Exiting test...")
#                 break
#             return result_text
#     except KeyboardInterrupt:
#         print("\nStopped.")
#     finally:
#         asr.close()



