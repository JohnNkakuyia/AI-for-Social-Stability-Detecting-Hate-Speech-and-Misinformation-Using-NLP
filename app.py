# ----------------------------------------------------------
# 🕊️ AI for Social Stability: Hate Speech Detection App
# ----------------------------------------------------------
import streamlit as st
import joblib
import numpy as np

# Load saved vectorizer and model
tfidf = joblib.load("tfidf_vectorizer.pkl")
model = joblib.load("hate_model.pkl")

# Label mapping
label_map = {0: "Hate Speech", 1: "Offensive", 2: "Normal"}
color_map = {"Hate Speech": "red", "Offensive": "orange", "Normal": "green"}

# Streamlit UI setup
st.set_page_config(page_title="AI for Social Stability", page_icon="🕊️", layout="centered")

st.title("🕊️ AI for Social Stability")
st.subheader("Detect Hate Speech & Misinformation using NLP")

# User input
user_input = st.text_area("Enter text to analyze:", placeholder="Type or paste a social media post...")

if st.button("Analyze Text"):
    if user_input.strip() == "":
        st.warning("⚠️ Please enter some text for analysis.")
    else:
        # Transform input using trained TF-IDF vectorizer
        input_vec = tfidf.transform([user_input])
        
        # Make prediction
        pred = model.predict(input_vec)[0]
        label = label_map[pred]
        
        # Display result
        st.markdown(f"### 🧭 Prediction: <span style='color:{color_map[label]}'>{label}</span>", unsafe_allow_html=True)
        
        # Explain with top words (optional)
        st.write("✅ The model analyzed text patterns and linguistic tone to make this classification.")

st.markdown("---")
st.caption("Developed by John the CEO 👑 | AI for Peace, Justice & Strong Institutions (SDG 16)")
