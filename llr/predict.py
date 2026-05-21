from app.model import Load_encoder, Load_model
import numpy as np

def predict_cancer(data):
    try:
        encoded_gender = Load_encoder.transform([data.GENDER])[0]
    except ValueError:
        raise ValueError(f"Invalid GENDER value: {data.GENDER}")

    X = np.array([[ 
        encoded_gender,
        int(data.AGE),
        int(data.SMOKING),
        int(data.YELLOW_FINGERS),
        int(data.ANXIETY),
        int(data.PEER_PRESSURE),
        int(data.CHRONIC_DISEASE),
        int(data.WHEEZING),
        int(data.ALCOHOL_CONSUMING),
        int(data.COUGHING),
        int(data.SHORT_OF_BREATH),
        int(data.SWALLOWING_DIFFICULTY),
        int(data.CHEST_PAIN)
    ]])

    prediction = Load_model.predict(X)
    if len(prediction.shape) > 1:
     prob = prediction[0][0]
     return 'Positive for Cancer' if prob > 0.5 else 'Negative for Cancer'
    else:
     return 'Positive for Cancer' if prediction[0] == 1 else 'Negative for Cancer'

