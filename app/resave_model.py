import joblib
m = joblib.load('models/best_model.pkl')
s = joblib.load('models/scaler.pkl')
joblib.dump(m, 'models/best_model.pkl')
joblib.dump(s, 'models/scaler.pkl')
print('Model re-saved')