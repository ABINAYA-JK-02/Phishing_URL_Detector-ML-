from flask import Flask, render_template, request
import joblib
import numpy as np
import os
import re

app = Flask(__name__)

MODEL_PATH = os.path.join(os.path.dirname(__file__), "model.pkl")
SCALER_PATH = os.path.join(os.path.dirname(__file__), "scaler.pkl")

model = joblib.load(MODEL_PATH)
scaler = joblib.load(SCALER_PATH)

def extract_features(url):
    u = str(url)
    features = []
    features.append(len(u))                 # url_length
    features.append(u.count('.'))           # count_dot
    features.append(u.count('@'))           # count_at
    features.append(u.count('-'))           # count_dash
    features.append(u.count('_'))           # count_underscore
    features.append(u.lower().count('https')) # count_https
    features.append(u.lower().count('http'))  # count_http
    features.append(u.count('/'))           # count_slash
    features.append(u.count('?'))           # count_question
    features.append(u.count('='))           # count_equal
    features.append(sum(c.isdigit() for c in u))  # digit_count
    features.append(sum(1 for c in u if not c.isalnum())) # special_char_count
    features.append(1 if re.search(r'//\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}', u) else 0) # has_ip
    suspicious_tokens = ['login','verify','secure','account','update','confirm','signin','wp-admin','ebay','paypal']
    features.append(int(any(tok in u.lower() for tok in suspicious_tokens)))
    arr = np.array(features).reshape(1, -1)
    return arr

@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    url = request.form.get("url", "")
    if not url:
        return render_template("index.html", error="Please enter a URL.")
    feats = extract_features(url)
    feats_scaled = scaler.transform(feats)
    pred = model.predict(feats_scaled)[0]
    prob = model.predict_proba(feats_scaled).max()
    label = "🚨 Phishing Website" if pred == 1 else "✅ Legitimate Website"
    return render_template("index.html", result=label, url=url, prob=f"{prob:.2f}")

if __name__ == "__main__":
    app.run(debug=True)
