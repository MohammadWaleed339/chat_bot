from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QTextEdit, QVBoxLayout, QDesktopWidget
from PyQt5.QtGui import QColor, QPainter, QPixmap, QBrush, QRadialGradient, QTextCursor
from PyQt5.QtCore import Qt, QTimer
from PyQt5 import QtGui, QtCore
import sys
from speech_to_text.stt_vosk import get_speech_from_vosk  # Import the speech-to-text function
from logic_llm.prompt_to_llm import query_ollama  # Import the LLM query function

# Custom widget to show chatbot conversation in a floating panel
class ChatPanel(QWidget):
    new_message = QtCore.pyqtSignal(str, str, bool)
    def __init__(self):
        super().__init__()

        self.setWindowTitle("J")
        # Make window frameless, always on top, and treated as a tool (non-taskbar)
        self.setWindowFlags(Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint | Qt.Tool)
        # Allow transparent background for custom painting
        self.setAttribute(Qt.WA_TranslucentBackground)
        # Set fixed size of the chat panel
        self.resize(600, 400)

        # Create a read-only text box to display messages
        self.chat_box = QTextEdit(self)
        self.chat_box.setReadOnly(True)
        self.messages = [] # to make mssg real time print

        self.new_message.connect(self._add_message)

        # Style the chat box with terminal-like theme
        # Dark semi-transparent background
        self.chat_box.setStyleSheet("""
            QTextEdit {
                background-color: rgba(10, 10, 30, 150);
                color: lightblue;                        
                font-size: 16px;                          
                padding: 10px;
                border: none;
            }
            QTextEdit QScrollBar {
                width: 0px;
                height: 0px;
            }
        """)

        # Add chat box to a layout with padding
        layout = QVBoxLayout(self)
        layout.addWidget(self.chat_box)
        layout.setContentsMargins(10, 10, 10, 10)  # Padding around the chat box
        self.setLayout(layout)

        # Position the widget in bottom-left corner of the screen
        screen_geometry = QDesktopWidget().availableGeometry()
        x = screen_geometry.left() + 20  # 20 px margin from left
        y = screen_geometry.bottom() - self.height() - 20  # 20 px from bottom
        self.move(x, y)

        # Show the chat panel window
        self.show()

    # Method to add a new message to the chat box
    def _add_message(self, sender, message, update_last=False):
        if update_last and self.messages and self.messages[-1]["sender"] == sender:
            # Update the last message text
            self.messages[-1]["message"] += message
            # Clear and re-render chat_box
            self.chat_box.clear()
            for msg in self.messages:
                self.chat_box.append(f"<b>{msg['sender']}:</b> {msg['message']}")
        else:
            # Add new message
            self.messages.append({"sender": sender, "message": message})
            self.chat_box.append(f"<b>{sender}:</b> {message}")

        self.chat_box.moveCursor(QtGui.QTextCursor.End)

    
    def add_message(self, sender, message, update_last=False):
        self.new_message.emit(sender, message, update_last)

    # Override paintEvent to draw custom blur effect in the background
    def paintEvent(self, event):
        painter = QPainter(self)

        width = self.width()
        height = self.height()

        # Create a transparent QPixmap to paint gradient effects
        gradient_pixmap = QPixmap(width, height)
        gradient_pixmap.fill(Qt.transparent)

        # Create a painter for drawing on the pixmap
        p = QPainter(gradient_pixmap)

        # Create a radial gradient for soft glowing edges
        radial = QRadialGradient(width / 2, height / 2, width / 2)
        radial.setColorAt(0.0, QColor(135, 206, 235, 60))  # Light sky blue in center
        radial.setColorAt(1.0, QColor(135, 206, 235, 0))   # Fully transparent at edge

        # Apply gradient as brush and draw it
        p.setBrush(QBrush(radial))
        p.setPen(Qt.NoPen)
        p.drawRect(0, 0, width, height)

        p.end()

        # Finally paint the gradient pixmap onto the main widget
        painter.drawPixmap(0, 0, gradient_pixmap)

# Entry point of the application
def main():
    # Start the Qt application
    app = QApplication(sys.argv)

    # Create an instance of the chat panel
    chat_window = ChatPanel()

    # Automatically close the app after 5 seconds
    QTimer.singleShot(5000, app.quit)

    # Run the application event loop
    sys.exit(app.exec_())
  

# Run the main function if script is executed
if __name__ == "__main__":
    main()
