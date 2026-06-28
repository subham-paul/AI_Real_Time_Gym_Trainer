import cv2
import time
import PoseModule as pm
import ExerciseModule as em
import AnalyticsModule as am
import VoiceModule as vm
import numpy as np

def draw_dashboard(img, exercise_name, counter, feedback, fps, duration, stats):
    h, w, _ = img.shape
    
    # Left Dashboard Overlay
    overlay = img.copy()
    cv2.rectangle(overlay, (0, 0), (420, 300), (0, 0, 0), -1)
    alpha = 0.7
    cv2.addWeighted(overlay, alpha, img, 1 - alpha, 0, img)

    # UI Content
    color_white = (255, 255, 255)
    color_green = (0, 255, 0)
    color_yellow = (0, 255, 255)

    cv2.putText(img, "AI FITNESS TRAINER", (20, 35), 
                cv2.FONT_HERSHEY_DUPLEX, 0.8, color_green, 2)
    
    cv2.putText(img, f"EXERCISE: {exercise_name}", (20, 75), 
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, color_white, 2)
    
    cv2.putText(img, f"REPS: {counter}", (20, 125), 
                cv2.FONT_HERSHEY_SIMPLEX, 1.5, color_green, 3)
    
    cv2.putText(img, f"FEEDBACK: {feedback}", (20, 175), 
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, color_yellow, 2)

    # Analytics Section
    cv2.putText(img, f"CALORIES: {stats['calories']} kcal", (20, 215), 
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, color_white, 1)
    cv2.putText(img, f"SETS COMPLETED: {stats['sets']}", (20, 245), 
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, color_white, 1)
    
    cv2.putText(img, f"FPS: {int(fps)} | TIME: {int(duration)}s", (20, 280), 
                cv2.FONT_HERSHEY_SIMPLEX, 0.5, color_white, 1)

    # Bottom Menu
    cv2.putText(img, "1: Curls | 2: Push-Ups | 3: Squats | 4: Lunges | Q: Quit", (w // 2 - 250, h - 20),
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, color_white, 1)

def main():
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Error: Could not open camera.")
        return

    p_time = 0
    start_time = time.time()
    
    detector = pm.PoseDetector(detection_con=0.7, track_con=0.7)
    recognizer = em.ExerciseRecognizer()
    analytics = am.FitnessAnalytics()
    voice = vm.VoiceAssistant()

    prev_counter = 0
    prev_feedback = ""

    while cap.isOpened():
        success, img = cap.read()
        if not success:
            break

        img = cv2.flip(img, 1)
        img = detector.find_pose(img, draw=True)
        lm_list = detector.find_position(img, draw=False)

        if len(lm_list) != 0:
            recognizer.process_exercise(detector, img)
            analytics.update_stats(recognizer.selected_exercise, recognizer.counter)
            
            # Handle Voice Feedback
            if recognizer.counter > prev_counter:
                voice.speak_count(recognizer.counter)
                prev_counter = recognizer.counter
            
            if recognizer.feedback != prev_feedback and "Rep" not in recognizer.feedback and "Squat" not in recognizer.feedback:
                voice.speak(recognizer.feedback)
                prev_feedback = recognizer.feedback

        c_time = time.time()
        fps = 1 / (c_time - p_time) if (c_time - p_time) > 0 else 0
        p_time = c_time
        duration = c_time - start_time

        stats = analytics.get_stats()
        draw_dashboard(img, recognizer.selected_exercise, recognizer.counter, 
                      recognizer.feedback, fps, duration, stats)

        cv2.imshow("AI-Powered Exercise Recognition System", img)
        
        key = cv2.waitKey(1) & 0xFF
        if key == ord('q'):
            break
        elif key in [ord('1'), ord('2'), ord('3'), ord('4')]:
            exercises = {"1": "Bicep Curls", "2": "Push-Ups", "3": "Squats", "4": "Lunges"}
            exercise_name = exercises[chr(key)]
            recognizer.set_exercise(exercise_name)
            voice.speak(f"Exercise changed to {exercise_name}")

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
