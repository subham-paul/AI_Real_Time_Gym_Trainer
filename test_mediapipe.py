import mediapipe as mp

print("MediaPipe Location:")
print(mp.__file__)

print("\nMediaPipe Version:")
print(mp.__version__)

print("\nHas solutions?")
print(hasattr(mp, "solutions"))