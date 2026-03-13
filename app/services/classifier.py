from transformers import pipeline
from app.core.config import settings

class EmotionClassifier:
    def __init__(self):
        """
        Instead of reading a local CSV, we load a model fine-tuned 
        specifically on the nelgiriyewithana/emotions Kaggle data.
        """
        # Model: distilbert-base-uncased-emotion is the gold standard for this dataset
        self.model_name = "bhadresh-savani/distilbert-base-uncased-emotion"
        
        # This downloads the 'intelligence' of the Kaggle data from the web
        self.classifier = pipeline(
            "text-classification", 
            model=self.model_name,
            return_all_scores=False
        )
        
        # Mapping the Kaggle/HuggingFace labels to your specific requirements
        self.label_map = {
            "joy": "happiness",
            "anger": "angry/hate",
            "sadness": "sadness",
            "fear": "fear",
            "love": "love",
            "surprise": "surprise"
        }

    def predict(self, text: str) -> dict:
        """
        Runs inference using the weights learned from the Kaggle dataset.
        """
        # 1. Get raw prediction from the model weights
        prediction = self.classifier(text)[0]
        raw_label = prediction['label']
        confidence = prediction['score']
        
        # 2. Map to your requested nomenclature
        friendly_label = self.label_map.get(raw_label, raw_label)
        
        return {
            "label": friendly_label,
            "confidence": round(confidence, 4)
        }