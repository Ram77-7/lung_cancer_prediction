from pydantic import BaseModel


class symptoms(BaseModel):
    GENDER:str
    AGE:int
    SMOKING:int
    YELLOW_FINGERS:int
    ANXIETY:int
    PEER_PRESSURE:int
    CHRONIC_DISEASE:int
    WHEEZING:int
    ALCOHOL_CONSUMING:int
    COUGHING:int
    SHORT_OF_BREATH:int
    SWALLOWING_DIFFICULTY:int
    CHEST_PAIN:int

