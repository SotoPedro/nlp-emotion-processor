from fastapi import APIRouter, BackgroundTasks, Request, HTTPException
from pydantic import BaseModel
from app.services.preprocessor import clean_nlp_text

router = APIRouter()

class AnalyzeRequest(BaseModel):
    text: str
    area: str

@router.post("/analyze")
async def analyze_stream(request_data: AnalyzeRequest, request: Request, background_tasks: BackgroundTasks):
    # Access the shared state initialized in lifespan
    classifier = request.app.state.classifier
    engine = request.app.state.engine
    
    if not classifier:
        raise HTTPException(status_code=503, detail="Model not loaded")

    # 1. Immediate Preprocessing
    clean_text = clean_nlp_text(request_data.text)
    
    # 2. Synchronous Inference (Required for the response)
    result = classifier.predict(clean_text)

    emotion_label = result['label']
    
    
    # 3. Asynchronous Persistence (Background Task)
    background_tasks.add_task(engine.save_event, emotion_label, request_data.area)
    
    return {"emotion": result, "processed": True}