"""Re-save the model in the current Python environment (venv)"""
import joblib

# Load with the venv Python
m = joblib.load('models/best_model.pkl')
s = joblib.load('models/scaler.pkl')

# Re-save with the venv Python
joblib.dump(m, 'models/best_model.pkl')
joblib.dump(s, 'models/scaler.pkl')

print('Model re-saved successfully')