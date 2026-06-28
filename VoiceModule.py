import pyttsx3
import threading

class VoiceAssistant:
    def __init__(self):
        self.engine = pyttsx3.init()
        self.last_feedback = ""
        
        # Configure voice settings
        voices = self.engine.getProperty('voices')
        if len(voices) > 0:
            # Usually index 1 is female, 0 is male
            self.engine.setProperty('voice', voices[1].id if len(voices) > 1 else voices[0].id)
        self.engine.setProperty('rate', 160)  # Speed of speech
        
    def _speak(self, text):
        try:
            self.engine.say(text)
            self.engine.runAndWait()
        except Exception as e:
            print(f"Voice error: {e}")

    def speak(self, text):
        # Only speak if the feedback is different or it's a rep count
        if text != self.last_feedback or "Good Rep" in text or "Great Squat" in text:
            self.last_feedback = text
            # Use threading to prevent blocking the video feed
            thread = threading.Thread(target=self._speak, args=(text,))
            thread.start()
            
    def speak_count(self, count):
        thread = threading.Thread(target=self._speak, args=(str(count),))
        thread.start()
