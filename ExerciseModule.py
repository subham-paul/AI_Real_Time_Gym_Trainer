import numpy as np

class ExerciseRecognizer:
    def __init__(self):
        self.counter = 0
        self.stage = None  # 'up' or 'down'
        self.feedback = "Get Ready"
        self.selected_exercise = "Bicep Curls"
        
    def set_exercise(self, exercise_name):
        if self.selected_exercise != exercise_name:
            self.selected_exercise = exercise_name
            self.counter = 0
            self.stage = None
            self.feedback = f"Switched to {exercise_name}"

    def process_exercise(self, detector, img):
        if self.selected_exercise == "Bicep Curls":
            self.count_bicep_curls(detector, img)
        elif self.selected_exercise == "Push-Ups":
            self.count_pushups(detector, img)
        elif self.selected_exercise == "Squats":
            self.count_squats(detector, img)
        elif self.selected_exercise == "Lunges":
            self.count_lunges(detector, img)

    def count_bicep_curls(self, detector, img):
        # Right Arm: Shoulder(12), Elbow(14), Wrist(16)
        angle = detector.find_angle(img, 12, 14, 16)
        
        # We use a percentage to normalize the movement
        # 30 degrees is fully curled, 160 degrees is fully extended
        per = np.interp(angle, (30, 160), (100, 0))
        
        # State machine logic to prevent accidental counting
        if per == 100:
            if self.stage == "down":
                self.counter += 1
                self.stage = "up"
                self.feedback = "Good Rep!"
        if per == 0:
            self.stage = "down"
            self.feedback = "Go Up"
            
    def count_pushups(self, detector, img):
        # Shoulder(12), Elbow(14), Wrist(16)
        angle = detector.find_angle(img, 12, 14, 16)
        # Back Alignment: Shoulder(12), Hip(24), Ankle(28)
        back_angle = detector.find_angle(img, 12, 24, 28, draw=False)
        
        per = np.interp(angle, (90, 160), (100, 0))
        
        if back_angle < 150:
            self.feedback = "Fix Your Back"
        else:
            if per == 100:
                if self.stage == "up":
                    self.counter += 1
                    self.stage = "down"
                    self.feedback = "Great Pushup!"
            if per == 0:
                self.stage = "up"
                self.feedback = "Lower Your Chest"

    def count_squats(self, detector, img):
        # Hip(24), Knee(26), Ankle(28)
        angle = detector.find_angle(img, 24, 26, 28)
        per = np.interp(angle, (90, 160), (100, 0))
        
        if per == 100:
            if self.stage == "up":
                self.counter += 1
                self.stage = "down"
                self.feedback = "Good Squat!"
        if per == 0:
            self.stage = "up"
            self.feedback = "Go Lower"

    def count_lunges(self, detector, img):
        # Right Knee: Hip(24), Knee(26), Ankle(28)
        angle = detector.find_angle(img, 24, 26, 28)
        per = np.interp(angle, (90, 160), (100, 0))
        
        if per == 100:
            if self.stage == "up":
                self.counter += 1
                self.stage = "down"
                self.feedback = "Excellent Lunge!"
        if per == 0:
            self.stage = "up"
            self.feedback = "Step and Lower"
