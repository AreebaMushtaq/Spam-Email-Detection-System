import streamlit as st
import pickle
import re

# 📦 Load saved model
model = pickle.load(open("model.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))

# 🧹 Same cleaning function (VERY IMPORTANT: must match training)
def clean_text(text):
    text = str(text).lower()
    text = re.sub(r'http\S+', '', text)
    text = re.sub(r'[^a-zA-Z0-9\s]', '', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text

# 🤖 Prediction function
def predict_email(text):
    text = clean_text(text)
    vec = vectorizer.transform([text])
    pred = model.predict(vec)[0]
    return pred

# 🎨 UI DESIGN
st.set_page_config(page_title="Spam Detector", page_icon="📧")

st.markdown(
    "<h1 style='text-align: center; color: #4CAF50;'>📧 Email Spam Detector</h1>",
    unsafe_allow_html=True
)

st.write("### Enter your email content below:")

# Input box
user_input = st.text_area("✉️ Email Text", height=150)

# Button
if st.button("🔍 Check Email"):
    if user_input.strip() == "":
        st.warning("Please enter some text!")
    else:
        result = predict_email(user_input)

        if result == 1:
            st.error("🚫 This is SPAM!")
        else:
            st.success("✅ This is NOT SPAM!")

