# 🎓 Admission Prediction Web App

The **Admission Prediction App** is a Machine Learning web application built using **Flask, Python, and Scikit-learn**.  
The application predicts the **probability of admission** for a student based on input academic features.

The trained model is integrated into a **Flask web interface**, and the application is **deployed online using Streamlit Cloud** for easy access.

---

# 🚀 Features

- Predict **student admission probability**
- Simple **web interface for user input**
- Uses a trained **Machine Learning model**
- Input features processed using **data scaling**
- Displays predicted **admission percentage**
- Lightweight and fast prediction system
- Deployed online for public access

---

# 📊 Input Parameters

The prediction is based on several academic parameters entered by the user, such as:

- GRE Score
- TOEFL Score
- University Rating
- SOP Strength
- LOR Strength
- CGPA
- Research Experience

These inputs are processed and scaled before being passed to the machine learning model.

---

# 🧠 Machine Learning Model

- **Algorithm:** Regression Model
- **Libraries:** Scikit-learn
- **Preprocessing:** StandardScaler
- **Model Storage:** Pickle (`model.pkl`)
- **Scaler Storage:** Pickle (`scaler_pickle`)

The trained model predicts the **chance of admission as a percentage**.

---

# 🛠️ Technologies Used

| Technology | Purpose |
|------------|--------|
| Python | Core programming language |
| Flask | Backend web framework |
| HTML/CSS | Frontend templates |
| NumPy | Numerical operations |
| Scikit-learn | Machine learning |
| Pickle | Model serialization |
| Streamlit Cloud | Deployment |

---

# 📂 Project Structure

```
admission-prediction/
│
├── templates/
│   ├── index.html
│   └── results.html
│
├── model.pkl
├── scaler_pickle
├── app.py
└── README.md
```

---

# ⚙️ Installation & Setup

## 1️⃣ Clone the repository

```bash
git clone https://github.com/harithaharikumar100-gif/Admission_Prediction.git
```

---

## 2️⃣ Navigate to the project folder

```bash
cd Admission_Prediction
```

---


---

## 5️⃣ Install dependencies

```bash
pip install flask numpy scikit-learn
```

---

## 6️⃣ Run the Flask application

```bash
python app.py
```

---

## 7️⃣ Open in browser

```
http://127.0.0.1:5000/
```

---


# 🧠 Key Learning Outcomes

This project demonstrates:

- Building **Machine Learning web applications**
- Integrating **ML models with Flask**
- Using **Pickle for model deployment**
- Creating **HTML templates for prediction apps**
- Deploying ML applications online

---

# 📌 Future Improvements

- Improve UI design
- Add model performance metrics
- Add data visualization
- Deploy with Docker
- Build REST API for predictions

---

# 👩‍💻 Author

**Haritha P**

GitHub:  
https://github.com/harithaharikumar100-gif

---

# 📜 License

This project is open-source and created for **learning and educational purposes**.

---

⭐ If you found this project useful, consider **starring the repository**!
