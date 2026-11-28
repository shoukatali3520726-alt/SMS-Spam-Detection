
import streamlit as st
import pickle

# Load trained model
with open("spam_model.pkl", "rb") as file:
    model = pickle.load(file)

# Load TF-IDF vectorizer
with open("tfidf_vectorizer.pkl", "rb") as file:
    tfidf = pickle.load(file)

# Page configuration
st.set_page_config(
    page_title="SMS Spam Detector",
    page_icon="📩",
    layout="centered"
)

st.title("📩 SMS Spam Detector")
st.write("AI-powered SMS classification system")

# User input
message = st.text_area(
    "Enter your SMS message:",
    placeholder="Type your message here..."
)

if st.button("Check Message", type="primary"):

    if message.strip() == "":
        st.warning("Please enter a message!")

    else:
        message_vector = tfidf.transform([message])

        prediction = model.predict(message_vector)[0]

        if prediction == "spam":
            st.error("⚠️ This message is SPAM!")
        else:
            st.success("✅ This message is HAM (Normal)!")

st.divider()

st.caption("Powered by Machine Learning | Random Forest")
st.caption("Developed by Shoukat Ali")

