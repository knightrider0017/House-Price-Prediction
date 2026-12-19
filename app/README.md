# House Price Prediction - Prototype Apps

This folder contains two prototype applications for the house price prediction model.

## Files

- `predict.py` - Command-line interface (CLI) app
- `streamlit_app.py` - Web app using Streamlit
- `README.md` - This file

## Prerequisites

Before running either app, you must **train and save the model** by running the Jupyter notebook:

1. Open `notebook/house_price_prediction.ipynb`
2. Run all cells (this trains the model and saves it to `../models/`)
3. The model files `best_model.pkl` and `scaler.pkl` will be created

---

## Option 1: CLI App (predict.py)

### Run it:
```bash
cd app
python predict.py
```

### What it does:
- Prompts you for each house feature (with sensible defaults)
- Shows the predicted price with a confidence interval
- Lets you predict multiple houses in one session

---

## Option 2: Streamlit Web App (streamlit_app.py)

### Install Streamlit (if not already installed):
```bash
pip install streamlit --break-system-packages
```

### Run it:
```bash
cd app
streamlit run streamlit_app.py
```

### What it does:
- Opens in your browser at `http://localhost:8501`
- Interactive sliders for all 8 features
- Real-time price prediction
- Visual feature importance chart
- Clean, professional UI

---

## Troubleshooting

**"Model not found" error:**
- Make sure you ran the Jupyter notebook completely
- Check that `../models/best_model.pkl` and `../models/scaler.pkl` exist

**Streamlit not found:**
- Run: `pip install streamlit --break-system-packages`

**Port already in use:**
- Streamlit will automatically try another port (8502, 8503, etc.)

---

## For Your Presentation

The Streamlit app is perfect for live demos during your project presentation:
1. Start the app before your presentation
2. Keep the browser tab open
3. During demo, adjust sliders and show real-time predictions
4. Explain how each feature affects the price using the feature importance chart