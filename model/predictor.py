import random

class DeepFakePredictor:
    def predict(self, file_path):
        confidence = round(random.uniform(0.4, 0.95), 2)
        label = "FAKE" if confidence > 0.6 else "REAL"

        return {
            "file_path": file_path,
            "label": label,
            "confidence": confidence
        }
