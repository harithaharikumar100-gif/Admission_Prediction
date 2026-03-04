import numpy as np
import pickle
import os
from flask import Flask, request, render_template

app = Flask(__name__)

# Check files
print("Files in folder:", os.listdir())

# Load model
model = pickle.load(open('model.pkl', 'rb'))
scaler = pickle.load(open('scaler_pickle', 'rb'))

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    features = [float(x) for x in request.form.values()]
    final_input = np.array(features).reshape(1, -1)
    final_input_scaled = scaler.transform(final_input)
    prediction = model.predict(final_input_scaled)

    return render_template('results.html',
                           prediction_text=f"Prediction: {round(prediction[0]*100,2)}")

if __name__ == "__main__":
    app.run(debug=True)