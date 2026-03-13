import os
from pathlib import Path

# Absolute path to the project root
ROOT_DIR = Path(__file__).resolve().parent.parent.parent

class Settings:
    PROJECT_NAME: str = "NLP Emotion Processor"
    # Dynamic pathing to your CSV
    DATASET_PATH: str = os.path.join(ROOT_DIR, "app", "data", "text.csv")
    MODEL_NAME: str = "bhadresh-savani/distilbert-base-uncased-emotion"

settings = Settings()