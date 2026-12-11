
from fastapi import FastAPI, Path, HTTPException
from typing import Annotated

app = FastAPI()

ai_models = [
    {
        "id": 1,
        "name": "GPT",
        "provider": "OpenAI",
        "task": "text-generation"
    },
    {
        "id": 2,
        "name": "Gemini",
        "provider": "Google",
        "task": "multimodal"
    },
    {
        "id": 3,
        "name": "Llama",
        "provider": "Meta",
        "task": "text-generation"
    },
    {
        "id": 4,
        "name": "BERT",
        "provider": "Google",
        "task": "classification"
    }
]


@app.get("/")
def root():
    return {"message": "hello fastapi"}


@app.get("/sid")
def sid():
    return "hello sid"


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.get("/about")
def about():
    return {
        "name": "Siddharth Singh",
        "role": "Aspiring AI Engineer",
        "learning": "FastAPI"
    }


@app.get("/models")
def models():
    return {
        "models": ai_models,
        "total": len(ai_models)
    }


@app.get("/models/latest")
def get_model_latest():
    if not ai_models:
        raise HTTPException(
            status_code=404,
            detail="No models available"
        )

    return ai_models[-1]


@app.get("/models/{model_id}")
def get_model(model_id: Annotated[int, Path(gt=0)]):

    for model in ai_models:
        if model["id"] == model_id:
            return model

    raise HTTPException(
        status_code=404,
        detail="Model not found"
    )


@app.get("/models/{model_id}/provider")
def get_model_provider(model_id: Annotated[int, Path(gt=0)]):

    for model in ai_models:
        if model["id"] == model_id:
            return {
                "name": model["name"],
                "provider": model["provider"]
            }

    raise HTTPException(
        status_code=404,
        detail="Model not found"
    )
