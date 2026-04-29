import streamlit as st
import numpy as np
import joblib

# -------------------------------
# Load trained model
# -------------------------------
model = joblib.load("model.pkl")

# -------------------------------
# App Title
# -------------------------------
st.title("YouTube Ad Revenue Prediction App")

st.write(
    "This application predicts the estimated ad revenue of a YouTube video "
    "based on its performance metrics such as views, likes, comments, and watch time."
)

st.markdown("### Enter Video Details")

# -------------------------------
# User Inputs
# -------------------------------
views = st.number_input("Number of Views", min_value=0)
likes = st.number_input("Number of Likes", min_value=0)
comments = st.number_input("Number of Comments", min_value=0)
watch_time = st.number_input("Watch Time (in minutes)", min_value=0)
video_length = st.number_input("Video Length (in minutes)", min_value=0)
subscribers = st.number_input("Channel Subscribers", min_value=0)

category = st.selectbox("Video Category", ["Entertainment", "Education", "Gaming"])
device = st.selectbox("Device Type", ["Mobile", "Desktop", "Tablet"])
country = st.selectbox("Country", ["US", "IN", "UK"])

# -------------------------------
# Encoding (same as training)
# -------------------------------
category_map = {"Entertainment": 0, "Education": 1, "Gaming": 2}
device_map = {"Mobile": 0, "Desktop": 1, "Tablet": 2}
country_map = {"US": 0, "IN": 1, "UK": 2}

# -------------------------------
# Prediction Button
# -------------------------------
if st.button("Predict Ad Revenue"):

    # Basic validation
    if views == 0:
        st.warning("Please enter at least some views to get a meaningful prediction.")

    else:
        # Prepare input data (same order as training)
        input_data = np.array([[views, likes, comments, watch_time,
                                video_length, subscribers,
                                category_map[category],
                                device_map[device],
                                country_map[country]]])

        # Make prediction
        prediction = model.predict(input_data)

        # Prevent negative values
        predicted_value = max(0, prediction[0])

        # Display result
        st.success(f"💰 Estimated Ad Revenue: ${predicted_value:.2f}")

        # Extra feedback
        if predicted_value == 0:
            st.warning("Prediction is very low. Try increasing views or engagement.")

# -------------------------------
# Footer Note
# -------------------------------
st.write(
    "Note: This prediction is based on historical data and may vary in real-world scenarios."
)