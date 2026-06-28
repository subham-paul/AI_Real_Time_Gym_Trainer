import cv2
import mediapipe as mp
import math
import time

class PoseDetector:
    """
    A class to detect human poses using MediaPipe.
    """
    def __init__(self, mode=False, model_complexity=1, smooth=True,
                 detection_con=0.5, track_con=0.5):
        self.mode = mode
        self.model_complexity = model_complexity
        self.smooth = smooth
        self.detection_con = detection_con
        self.track_con = track_con

        self.mp_draw = mp.solutions.drawing_utils
        self.mp_pose = mp.solutions.pose
        self.pose = self.mp_pose.Pose(static_image_mode=self.mode,
                                      model_complexity=self.model_complexity,
                                      smooth_landmarks=self.smooth,
                                      min_detection_confidence=self.detection_con,
                                      min_tracking_confidence=self.track_con)
        self.lm_list = []

    def find_pose(self, img, draw=True):
        """
        Processes the image and finds the pose landmarks.
        """
        if img is None:
            return None
        img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        self.results = self.pose.process(img_rgb)
        if self.results.pose_landmarks:
            if draw:
                self.mp_draw.draw_landmarks(img, self.results.pose_landmarks,
                                           self.mp_pose.POSE_CONNECTIONS)
        return img

    def find_position(self, img, draw=True):
        """
        Extracts landmark positions into a list.
        """
        self.lm_list = []
        if self.results.pose_landmarks:
            for id, lm in enumerate(self.results.pose_landmarks.landmark):
                h, w, c = img.shape
                cx, cy = int(lm.x * w), int(lm.y * h)
                self.lm_list.append([id, cx, cy])
                if draw:
                    cv2.circle(img, (cx, cy), 5, (255, 0, 0), cv2.FILLED)
        return self.lm_list

    def find_angle(self, img, p1, p2, p3, draw=True):
        """
        Calculates the angle between three landmarks.
        """
        if not self.lm_list or len(self.lm_list) <= max(p1, p2, p3):
            return 0

        # Get the landmarks
        x1, y1 = self.lm_list[p1][1:]
        x2, y2 = self.lm_list[p2][1:]
        x3, y3 = self.lm_list[p3][1:]

        # Calculate the Angle
        angle = math.degrees(math.atan2(y3 - y2, x3 - x2) -
                             math.atan2(y1 - y2, x1 - x2))
        
        angle = abs(angle)
        if angle > 180:
            angle = 360 - angle

        # Draw the angle visualization
        if draw:
            cv2.line(img, (x1, y1), (x2, y2), (255, 255, 255), 3)
            cv2.line(img, (x3, y3), (x2, y2), (255, 255, 255), 3)
            cv2.circle(img, (x1, y1), 10, (0, 0, 255), cv2.FILLED)
            cv2.circle(img, (x2, y2), 10, (0, 0, 255), cv2.FILLED)
            cv2.circle(img, (x3, y3), 10, (0, 0, 255), cv2.FILLED)
            cv2.putText(img, str(int(angle)), (x2 - 50, y2 + 50),
                        cv2.FONT_HERSHEY_PLAIN, 2, (0, 0, 255), 2)
        return angle

def main():
    """
    Test code for the module.
    """
    cap = cv2.VideoCapture(0)
    p_time = 0
    detector = PoseDetector()
    while cap.isOpened():
        success, img = cap.read()
        if not success:
            break
        img = detector.find_pose(img)
        lm_list = detector.find_position(img, draw=False)
        
        c_time = time.time()
        fps = 1 / (c_time - p_time) if (c_time - p_time) > 0 else 0
        p_time = c_time

        cv2.putText(img, f"FPS: {int(fps)}", (70, 50), cv2.FONT_HERSHEY_PLAIN, 3,
                    (255, 0, 0), 3)

        cv2.imshow("Pose Module Test", img)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
