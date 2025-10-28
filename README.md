# Phishing URL Detector (ready-to-run)

This package contains a small Flask web app that classifies URLs as phishing or legitimate using a RandomForest model.
**Note:** The included model was trained on a synthetic dataset generated locally for convenience. For production accuracy, retrain using a real dataset such as PhishTank or a Kaggle phishing dataset.

## Included files
- `app.py` - Flask web application.
- `model.pkl`, `scaler.pkl` - trained model and scaler (trained on synthetic data).
- `synthetic_phishing_dataset.csv` - synthetic dataset used to train the included model.
- `train.py` - script to retrain the model (uses `synthetic_phishing_dataset.csv`).
- `templates/index.html` - frontend UI.
- `requirements.txt` - Python dependencies.
- `meta.json` - simple metadata (size, accuracy on synthetic test).
- `README.md` - this file.

## Run locally
1. Create a virtual environment (recommended) and install dependencies:
   ```
   pip install -r requirements.txt
   ```
2. (Optional) Retrain the model:
   ```
   python train.py
   ```
3. Run the app:
   ```
   python app.py
   ```
4. Open http://127.0.0.1:5000 in your browser.

## Improve model with real data
Replace `synthetic_phishing_dataset.csv` with a real labeled dataset (PhishTank or Kaggle), then run `python train.py` to create new `model.pkl` and `scaler.pkl`.
