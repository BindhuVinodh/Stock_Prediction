from fastapi import FastAPI

from app.schemas import StockFeatures
from app.predictor import predict


app = FastAPI(
    title="Reliance Stock Prediction API",
    description="Predict next-day Reliance stock closing price",
    version="1.0.0"
)


@app.get("/")
def home():

    return {
        "message": "Reliance Stock Prediction API",
        "status": "running"
    }


@app.post("/predict")
def make_prediction(data: StockFeatures):

    prediction = predict(
        data.model_dump()
    )

    return {
        "predicted_future_close": prediction
    }

if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "app.main:app",
        host="127.0.0.1",
        port=8000,
        reload=True
    )