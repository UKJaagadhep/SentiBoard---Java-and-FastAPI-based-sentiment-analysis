from fastapi import APIRouter
from core.logic.inference_onnx import sentiment_analyzer
from core.schemas.input import APIInput
from core.schemas.output import APIOutput

sentiment_router = APIRouter()

@sentiment_router.post("/analyze", response_model = APIOutput)
async def sentiment(input : APIInput):
    return sentiment_analyzer(input.text)
