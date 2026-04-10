import pickle
import numpy as np

model = pickle.load(open("model.pkl", "rb"))

def predict_energy(temp, hour, day, appliances):
    input_data = np.array([[temp, hour, day, appliances]])
    prediction = model.predict(input_data)
    return prediction[0]