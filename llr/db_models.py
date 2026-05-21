from sqlalchemy import Column, Integer, Float, DateTime, String
from datetime import datetime
from app.database import Base

class DiseasePrediction(Base):
    __tablename__ = "disease_prediction"   # ✅ FIX HERE

    ID = Column(Integer, primary_key=True, index=True)  # lowercase recommended
    GENDER = Column(Integer)
    AGE = Column(Integer)
    SMOKING = Column(Integer)
    YELLOW_FINGERS = Column(Integer)
    ANXIETY = Column(Integer)
    PEER_PRESSURE = Column(Integer)   
    CHRONIC_DISEASE = Column(Integer)
    WHEEZING = Column(Integer)
    ALCOHOL_CONSUMING = Column(Integer)
    COUGHING = Column(Integer)
    SHORT_OF_BREATH = Column(Integer)
    SWALLOWING_DIFFICULTY = Column(Integer)
    CHEST_PAIN = Column(Integer)
    PREDICTION = Column(String(20))
    created_at = Column(DateTime, default=datetime.utcnow)
