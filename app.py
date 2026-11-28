
from flask import Flask, render_template, request, jsonify
import pickle

app = Flask(__name__)

# Load trained ML model
with open("spam_model.pkl", "rb") as file:
    model = pickle.load(file)

# Load TF-IDF vectorizer
with open("tfidf_vectorizer.pkl", "rb") as file:
    tfidf = pickle.load(file)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()

    message = data.get("message", "").strip()

    if not message:
        return jsonify({"error": "Please enter a message"}), 400

    # Convert message into numerical features
    message_vector = tfidf.transform([message])

    # Predict message
    prediction = model.predict(message_vector)[0]

    if prediction == "spam":
        result = "Spam"
    else:
        result = "Ham"

    return jsonify({
        "prediction": result
    })


if __name__ == "__main__":
    app.run(debug=True)
