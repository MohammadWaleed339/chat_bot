from PyQt5.QtWidgets import QApplication
from PyQt5.QtCore import QTimer  # QObject, pyqtSignal
from gui import ChatPanel 
from speech_to_text.stt_vosk import get_speech_from_vosk, screenshot_base64
from logic_llm.prompt_to_llm import query_ollama
from text_to_speech.tts import SpeakerManager
import sys
import threading
import os
# import time

# Use a Global flag to stop the background loop
running = True

def cleanup():
    global running
    running = False
    print("Cleanup complete.")

speaker = SpeakerManager(lag_count=20) # new speaker

def run_bot(chat_window, app):
    global running
    print('runbot started')
    # Define the prompt you wanted to include
    guide_prompt = (
        """ Say I did not understand question if you do not understand something, do not say anything beyond that, you are
        a general purpose chat bot that can answer mainly everything, keep the responses short and too the point"""
        )

    while running:
        # 1. Get speech input
        text = get_speech_from_vosk()
        
        if not text.strip():
            continue 

        # 2. Check for exit commands
        if text.lower() in ["exit", "quit", "stop", "stop stop", "cut power"]:
            running = False
            # Use QTimer to ensure the close happens on the Main GUI Thread
            QTimer.singleShot(0, chat_window.close)
            QTimer.singleShot(100, app.quit)
            os._exit(0)
            break
        
        # 3. Process and UI Update
        # screenshot = screenshot_base64()
        
        # Adding message to UI (Ensure your ChatPanel is thread-safe or uses signals)
        chat_window.add_message("You", text)
        
        # 4. Query with the guide_prompt added
        full_prompt = f"{guide_prompt}\nUser Question: {text}"
        reply = query_ollama(full_prompt) #, screenshot
        # Handle streaming and TTS
        for chunk in reply:
             chat_window.add_message("BOT", chunk, update_last= True)
             speaker.speak_async(chunk)

def main():
    global app
    app = QApplication(sys.argv)
    chat_window = ChatPanel()
    chat_window.show()

    # Pass references to the thread
    bot_thread = threading.Thread(target=run_bot, args=(chat_window, app), daemon=True)
    bot_thread.start()

    # app.aboutToQuit.connect(lambda: os._exit(0))

    # Execute the app and exit the script when done
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()
