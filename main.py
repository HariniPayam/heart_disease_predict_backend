from fastapi import FastAPI,HTTPException #predefined
from predict import predict_heart_disease #userdefined
app=FastAPI()
@app.post("/HEART PREDICTION")
def heart_predict(features: list[float]):
    try:
        risk=predict_heart_disease(features)
        return {"risk_score":risk}
    except Exception as e:
        raise HTTPException(status_code=500,detail=str(e))