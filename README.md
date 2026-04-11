# ⚡ Smart Energy Consumption Prediction System

## 📌 Project Overview
The Smart Energy Consumption Prediction System is a Machine Learning-based web application that predicts household electricity consumption (kWh) based on environmental and usage factors such as temperature, hour of the day, day of the week, and number of appliances used. The system is designed to help users optimize energy usage, reduce electricity waste, and make smarter energy decisions using data-driven insights. The project is deployed using Streamlit for an interactive real-time user experience.

---

## 🎯 Objective
The main objective of this project is to build an intelligent system that can:
- Predict energy consumption accurately
- Help users reduce electricity usage
- Provide real-time predictions
- Simulate smart energy monitoring systems

---

## 📊 Problem Statement
In real-world scenarios, households and organizations often fail to track and optimize their electricity consumption. This leads to unnecessary energy wastage and higher electricity bills. This project solves this problem by using machine learning to predict energy usage based on user inputs and provide smart recommendations.

---

## 🧠 Machine Learning Approach
- Model Used: Random Forest Regressor
- Type: Regression Problem
- Why this model?
  - Handles non-linear relationships
  - High accuracy for small and medium datasets
  - Reduces overfitting compared to simple models

---

## 📁 Dataset Information
The dataset contains the following features:

| Feature | Description |
|--------|-------------|
| Temperature | Environmental temperature |
| Hour | Hour of the day (0–23) |
| DayOfWeek | Day of week (1=Monday, 7=Sunday) |
| Appliances | Number of appliances used |
| EnergyConsumption | Target variable (kWh) |

---

## ⚙️ Project Workflow

### 1️⃣ Data Collection
A small dataset containing energy usage patterns is used for training the model.

### 2️⃣ Data Preprocessing
- Missing values handled
- Feature selection performed
- Data cleaned using Pandas

### 3️⃣ Model Training
- Dataset split into training and testing sets
- Random Forest Regressor trained on input features
- Model evaluated for accuracy

### 4️⃣ Model Saving
- Trained model saved using `pickle` as `model.pkl`

### 5️⃣ Web App Development
- Streamlit used to create interactive UI
- User inputs taken via sliders
- Predictions displayed in real-time

### 6️⃣ Deployment
- Application can be run locally using Streamlit
- Can be deployed on Streamlit Cloud or any cloud platform

---

## 🖥️ Project Structure


energy-consumption-prediction/
│
├── data/
│ └── energy-data.csv
│
├── src/
│ ├── train.py
│ └── predict.py
│
├── app.py
├── model.pkl
├── requirements.txt
└── README.md


---

## 🚀 How to Run the Project

### Step 1: Clone the Repository
```bash
git clone https://github.com/Ruchi-novadule/energy-consumption-prediction.git
cd energy-consumption-prediction

Step 2: Create Virtual Environment
python -m venv venv
venv\Scripts\activate   # For Windows

Step 3: Install Dependencies
pip install -r requirements.txt

Step 4: Train the Model
python src/train.py

This will generate the model.pkl file.

Step 5: Run the Application
streamlit run app.py
📊 Features of the System
⚡ Real-time energy consumption prediction
📈 Interactive Streamlit dashboard
🔄 Live simulation (updates every 5 seconds)
💡 Smart energy-saving suggestions
📊 Trend visualization using graphs


🧪 Input & Output Example
Input:
Temperature: 30°C
Hour: 14
DayOfWeek: 1
Appliances: 5
Output:
Predicted Energy Usage: 2.8 kWh
Suggestion: Energy usage is optimal

📈 Visualization
The system also provides trend graphs to show how energy consumption changes based on different inputs.

## 📸 Screenshots
### 🖥️ User Interface
![UI Screenshot](screenshots/ui.png)


💡 Key Features
Easy-to-use interface
Real-time prediction system
Machine learning-based backend
Smart recommendation system
Scalable architecture


🔮 Future Improvements
Integration with IoT smart meters
Deep learning-based prediction model
Cloud deployment (AWS / Azure / Streamlit Cloud)
Real-time sensor data integration
Mobile application development


👩‍💻 Technologies Used
Python
Pandas
NumPy
Scikit-learn
Streamlit
Matplotlib  

👩‍💻 Author
Ruchi Tiwari
