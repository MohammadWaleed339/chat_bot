import pyttsx3

# def speak(text):
#     engine = pyttsx3.init()
#     engine.say(text)
#     engine.runAndWait()

import threading
import queue
import pyttsx3
# from PyQt5.QtWidgets import QApplication
# from PyQt5.QtCore import QTimer

import pyttsx3
import threading
import queue

class SpeakerManager:
    def __init__(self, lag_count=20):
        self.speech_queue = queue.Queue()
        self.lag_count = lag_count
        self.running = True
        self.stop_flag = threading.Event() # new line
        self.thread = threading.Thread(target=self._run, daemon=True)
        self.thread.start()

    def _run(self):
        # Initialize engine ONLY inside the background thread
        engine = pyttsx3.init()
        # Optional: Adjust speed (150 is usually more natural than 200)
        engine.setProperty('rate', 200) 
        
        word_buffer = []

        while self.running:
            try:
                # Wait for a word/chunk from the main script
                chunk = self.speech_queue.get(timeout=0.5)
                if chunk:
                    # Filter out empty strings/whitespace
                    clean_chunk = chunk.strip()
                    if clean_chunk:
                        word_buffer.append(clean_chunk)

                # Speak once the buffer hits your "lag" requirement
                if len(word_buffer) >= self.lag_count or (word_buffer and any(c in chunk for c in ".!?")):
                    text_to_speak = " ".join(word_buffer)
                    if self.stop_flag.is_set():
                        engine.stop()
                        self.stop_flag.clear()
                    engine.say(text_to_speak)
                    engine.runAndWait()
                    word_buffer = []
                    # engine.say(text_to_speak)
                    # engine.runAndWait()
                    # word_buffer = [] # Clear buffer

                self.speech_queue.task_done()
            except queue.Empty:
                # If the LLM stopped sending, flush the remaining buffer
                # if not self.running and word_buffer:
                #     engine.say(" ".join(word_buffer))
                #     engine.runAndWait()
                #     word_buffer = []
                continue

    def speak_async(self, text):
        """Call this to add text to the speaking queue without blocking."""
        if text:
            self.speech_queue.put(text)

    def stop(self):
        """Stops the speaker thread."""
        self.running = False
