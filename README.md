# AI-Powered Exercise Recognition & Fitness Trainer System

An advanced, real-time AI fitness application built with Python, OpenCV, and MediaPipe. This system tracks human body poses, recognizes specific exercises, counts repetitions, analyzes posture, and provides live audio-visual feedback to act as a personal AI trainer.

---

## 🚀 Key Features

- **Real-Time Skeleton Tracking**: Tracks 33 body landmarks using MediaPipe Pose.
- **Exercise Recognition**: Automatically detects and counts reps for:
  - **Bicep Curls**
  - **Push-Ups**
  - **Squats**
  - **Lunges**
- **Posture Correction**: Live analysis of form (e.g., "Keep Your Back Straight", "Go Lower").
- **Voice Assistant**: Integrated TTS (Text-to-Speech) for loud and clear audio feedback and rep counting.
- **AI Dashboard Overlay**: Displays reps, sets, calories burned, workout duration, and FPS.
- **Modular Architecture**: Clean, scalable code separated into Pose, Exercise, Analytics, and Voice modules.

---

## 🛠️ Required Libraries

To run this project, you need Python installed on your system along with the following libraries:

- **OpenCV**: For video capture and image processing.
- **MediaPipe**: For high-fidelity body tracking.
- **NumPy**: For mathematical calculations and angle logic.
- **Pyttsx3**: For the AI Voice Assistant (Text-to-Speech).

### `requirements.txt`
You can copy and paste the following into a file named `requirements.txt`:

```text
opencv-python
mediapipe
numpy
pyttsx3
```

---

## 📥 Installation & Setup

### 1. Clone or Extract the Project
Ensure all project files (`main.py`, `PoseModule.py`, `ExerciseModule.py`, `AnalyticsModule.py`, `VoiceModule.py`) are in the same directory.

### 2. Create a Virtual Environment (Recommended)
```bash
python -m venv venv
```

### 3. Activate the Environment
- **Windows:**
  ```bash
  venv\Scripts\activate
  ```
- **macOS/Linux:**
  ```bash
  source venv/bin/activate
  ```

### 4. For already installed Dependencies add on requirements.txt file
```bash
pip freeze > requirements.txt
```

### 5. Install Dependencies
```bash
pip install -r requirements.txt
```

---

## 🎮 How to Run

Execute the main script to start the trainer:

```bash
python main.py
```

### Controls:
- **'1'**: Switch to Bicep Curls
- **'2'**: Switch to Push-Ups
- **'3'**: Switch to Squats
- **'4'**: Switch to Lunges
- **'Q'**: Quit the application

---

## 🎙️ Voice Command & Audio Feedback
The system uses a **multi-threaded Voice Assistant** to ensure zero lag during your workout.
- **Automatic Counting**: The AI will announce "One", "Two", etc., as you complete reps.
- **Live Coaching**: If your form is incorrect, the AI will speak corrections like "Keep your back straight" or "Go lower".
- **Confirmation**: Confirms exercise changes verbally (e.g., "Exercise changed to Squats").

---

## 📂 Project Structure
- `main.py`: The entry point and UI controller.
- `PoseModule.py`: Core logic for pose estimation and angle calculation.
- `ExerciseModule.py`: Exercise-specific movement logic and rep counting.
- `AnalyticsModule.py`: Calculates calories, sets, and performance metrics.
- `VoiceModule.py`: Handles asynchronous text-to-speech feedback.

---

## 📝 Future Enhancements
- Integration of more complex yoga poses.
- History logging to a database/CSV.
- Multi-person pose detection.
- Mobile app integration.

---
*Developed for Fitness & AI Research.*
"# AI_Real_Time_Gym_Trainer" 
