from fastapi import FastAPI

from backend.database import get_training_results, init_db
from backend.ml.train import train_model

app = FastAPI(
    title="GitHub Popularity ML Service",
    description="Backend service for training GitHub repository popularity model"
)


@app.on_event("startup")
def startup():
    init_db()


@app.get("/")
def root():
    return {
        "message": "GitHub Popularity ML Service API is running"
    }


@app.post("/train")
def train(model_name: str = "github_popularity_model"):
    result = train_model(model_name)
    return result


@app.get("/models")
def models():
    return get_training_results()