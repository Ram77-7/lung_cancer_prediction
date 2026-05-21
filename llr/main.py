from llr.schemas import symptoms
from llr.predict import predict_cancer
from fastapi import FastAPI,HTTPException,Depends
from sqlalchemy.orm import Session
from llr.dependencies import get_db
from llr.db_models import DiseasePrediction


app = FastAPI(title="Cancer Prediction API",version="1.0",description="API to predict cancer based on symptoms")

@app.get("/")
def read():
    return {"message":"welcome to cancer prediction api"}

@app.post("/predict")
def predict(data: symptoms, db: Session = Depends(get_db)):
    # 1. Make ML prediction
    result = predict_cancer(data)

    # 2. Store in DB
    record = DiseasePrediction(
        GENDER=data.GENDER,
        AGE=data.AGE,
        SMOKING=data.SMOKING,
        YELLOW_FINGERS=data.YELLOW_FINGERS,
        ANXIETY=data.ANXIETY,
        PEER_PRESSURE=data.PEER_PRESSURE,
        CHRONIC_DISEASE=data.CHRONIC_DISEASE,
        WHEEZING=data.WHEEZING,
        ALCOHOL_CONSUMING=data.ALCOHOL_CONSUMING,
        COUGHING=data.COUGHING,
        SHORT_OF_BREATH=data.SHORT_OF_BREATH,
        SWALLOWING_DIFFICULTY=data.SWALLOWING_DIFFICULTY,
        CHEST_PAIN=data.CHEST_PAIN,
        PREDICTION=str(result)
    )

    db.add(record)
    db.commit()
    db.refresh(record)

    # 3. Return response after storing
    return {
        "prediction": str(result),
        "record_id": record.ID
    }
