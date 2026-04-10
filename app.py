import streamlit as st
import time
import matplotlib.pyplot as plt
from src.predict import predict_energy

# Page config
st.set_page_config(page_title="Energy Predictor", layout="centered")

# Title
st.title("⚡ Smart Energy Consumption Predictor")
st.subheader("AI-based Real-Time Energy Optimization System")

# Input UI (clean layout)
col1, col2 = st.columns(2)

with col1:
    temp = st.slider("🌡 Temperature", 0, 50, 25)
    hour = st.slider("⏰ Hour of Day", 0, 23, 12)

with col2:
    day = st.slider("📅 Day of Week (1=Mon,7=Sun)", 1, 7, 1)
    appliances = st.slider("🏠 Appliances Used", 0, 20, 5)

# Prediction function
def get_prediction():
    return predict_energy(temp, hour, day, appliances)

# Single Prediction Button
if st.button("⚡ Predict Energy Usage"):
    result = get_prediction()

    st.markdown("### 📊 Prediction Result")
    st.success(f"Predicted Energy Usage: {round(result, 2)} kWh")

    # Suggestion system
    if result > 3:
        st.warning("⚡ High usage detected! Reduce appliances usage.")
    elif result > 2:
        st.info("⚡ Moderate usage. Optimize if possible.")
    else:
        st.success("✅ Energy usage is optimal!")

# Real-time simulation
if st.button("🔄 Start Live Prediction (5 sec)"):
    st.write("Running live simulation...")

    placeholder = st.empty()

    for i in range(5):
        result = get_prediction()
        placeholder.write(f"Live Prediction: {round(result,2)} kWh")
        time.sleep(5)

# Trend graph
if st.button("📈 Show Energy Trend"):
    values = []

    for i in range(5):
        appliances_variation = appliances + i
        pred = predict_energy(temp, hour, day, appliances_variation)
        values.append(pred)

    fig, ax = plt.subplots()
    ax.plot(values, marker='o')
    ax.set_title("Energy Consumption Trend")
    ax.set_xlabel("Scenario")
    ax.set_ylabel("kWh")

    st.pyplot(fig)

# Footer
st.markdown("---")
st.markdown("💡 Built with Machine Learning + Streamlit")