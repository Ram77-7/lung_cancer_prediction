import joblib
from sklearn.ensemble import RandomForestClassifier

Load_model = joblib.load('app/models/random_forest_model.pkl')

Load_encoder = joblib.load('app/models/le_gen.pkl')


print("Encoder classes:", Load_encoder.classes_)
print(Load_model.n_features_in_)

