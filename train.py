# train.py
# Optional training script: loads the included synthetic CSV, extracts features, retrains the model, and saves model.pkl and scaler.pkl
import pandas as pd
import joblib
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

def extract_features_from_url(url):
    import re
    u = str(url)
    features = {}
    features['url_length'] = len(u)
    features['count_dot'] = u.count('.')
    features['count_at'] = u.count('@')
    features['count_dash'] = u.count('-')
    features['count_underscore'] = u.count('_')
    features['count_https'] = u.lower().count('https')
    features['count_http'] = u.lower().count('http')
    features['count_slash'] = u.count('/')
    features['count_question'] = u.count('?')
    features['count_equal'] = u.count('=')
    features['digit_count'] = sum(c.isdigit() for c in u)
    features['special_char_count'] = sum(1 for c in u if not c.isalnum())
    features['has_ip'] = 1 if re.search(r'//\\d{1,3}\\.\\d{1,3}\\.\\d{1,3}\\.\\d{1,3}', u) else 0
    suspicious_tokens = ['login','verify','secure','account','update','confirm','signin','wp-admin','ebay','paypal']
    features['suspicious_token'] = int(any(tok in u.lower() for tok in suspicious_tokens))
    return features

df = pd.read_csv("synthetic_phishing_dataset.csv")
X = pd.DataFrame([extract_features_from_url(u) for u in df['URL']])
y = df['Label'].astype(int)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)
model = RandomForestClassifier(n_estimators=150, random_state=42)
model.fit(X_train_scaled, y_train)
y_pred = model.predict(X_test_scaled)
print("Accuracy:", accuracy_score(y_test, y_pred))
joblib.dump(model, "model.pkl")
joblib.dump(scaler, "scaler.pkl")
print("Saved model.pkl and scaler.pkl")
