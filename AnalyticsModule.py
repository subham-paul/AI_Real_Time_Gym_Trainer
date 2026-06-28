import time

class FitnessAnalytics:
    def __init__(self):
        self.calories_per_rep = {
            "Bicep Curls": 0.5,
            "Push-Ups": 0.8,
            "Squats": 1.0,
            "Lunges": 0.9
        }
        self.total_calories = 0
        self.total_reps = 0
        self.set_count = 0
        self.reps_per_set = 10
        
    def update_stats(self, exercise_name, current_reps):
        if current_reps > self.total_reps:
            self.total_reps = current_reps
            self.total_calories += self.calories_per_rep.get(exercise_name, 0.1)
            
            if self.total_reps % self.reps_per_set == 0:
                self.set_count += 1
                
    def get_stats(self):
        return {
            "calories": round(self.total_calories, 2),
            "sets": self.set_count,
            "total_reps": self.total_reps
        }
