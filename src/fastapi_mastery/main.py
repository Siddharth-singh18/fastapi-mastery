from fastapi import FastAPI
app=FastAPI()

@app.get("/")
def root():
    return {"message":"hello fastapi"}


@app.get("/sid")
def sid():
    return "hello sid"

@app.get("/health")
def health():
    return {"status":"healthy"}

@app.get("/about")
def about():
    return {    "name": "Siddharth Singh",
    "role": "Aspiring AI Engineer",
    "learning": "FastAPI"
}

@app.get("/models")
def models():
    return {"models": [
        "GPT",
        "Gemini",
        "Llama"
    ],
    "total": 3}