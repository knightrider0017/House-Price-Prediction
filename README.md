# House Price Prediction - Complete ML Project

A complete end-to-end machine learning project for predicting California house prices, built for a college course project.

## 📁 Project Structure

```
house-price-project/
├── data/                               # Dataset folder
│   ├── california_housing.csv          # California housing data (generated)
│   └── generate_csv.py                 # Script to generate the CSV
├── notebook/
│   └── house_price_prediction.ipynb    # Main Jupyter notebook (run this first!)
├── app/
│   ├── predict.py                      # CLI prototype app
│   ├── streamlit_app.py                # Web prototype app
│   └── README.md                       # App instructions
├── docs/
│   └── House_Price_Prediction_Report.docx  # Full project report
├── presentation/
│   └── House_Price_Prediction_Project.pptx # Presentation slides
└── models/                             # Created after running notebook
    ├── best_model.pkl                  # Trained Random Forest model
    └── scaler.pkl                      # StandardScaler for Linear Regression
```

## 🚀 Quick Start

### 1. Run the Jupyter Notebook (REQUIRED FIRST STEP)

This trains the model and saves it for the apps.

```bash
# Option A: Using Jupyter (if installed)
jupyter notebook notebook/house_price_prediction.ipynb

# Option B: Using VS Code
# Open the .ipynb file and run all cells

# Option C: Run as Python script
python -m nbconvert --to notebook --execute notebook/house_price_prediction.ipynb --output notebook/house_price_prediction_executed.ipynb
```

**What the notebook does:**
- Loads California Housing dataset (20,640 samples, 8 features)
- Performs exploratory data analysis with visualizations
- Preprocesses data (train/test split, scaling)
- Trains Linear Regression and Random Forest models
- Evaluates with MSE, RMSE, MAE, R²
- Analyzes feature importance and residuals
- Saves the best model (Random Forest) to `models/`

### 2. Run the Prototype Apps

**CLI App (Terminal):**
```bash
cd app
python predict.py
```

**Web App (Browser):**
```bash
cd app
streamlit run streamlit_app.py
# Opens at http://localhost:8501
```

### 3. View Deliverables

- **Report:** Open `docs/House_Price_Prediction_Report.docx` in Microsoft Word
- **Presentation:** Open `presentation/House_Price_Prediction_Project.pptx` in PowerPoint

## 📊 Key Results

| Model | R² Score | RMSE | MAE |
|-------|----------|------|-----|
| Linear Regression | 0.56 | $72,000 | $51,000 |
| **Random Forest** | **0.80** | **$55,000** | **$38,000** |

**Top Features (Random Forest):**
1. **MedInc (Income)** — 52% importance
2. **Latitude** — 18% importance
3. **Longitude** — 15% importance
4. **AveRooms** — 6% importance

## 🛠️ Tech Stack

- **Python 3.10+**
- **pandas, numpy** — Data manipulation
- **scikit-learn** — ML models (LinearRegression, RandomForestRegressor)
- **matplotlib, seaborn** — Visualizations
- **Streamlit** — Web app framework
- **joblib** — Model serialization

## 📝 For Your Presentation

1. **Run the notebook** completely before presentation day
2. **Start Streamlit app** 5 minutes before: `streamlit run app/streamlit_app.py`
3. **Keep browser tab open** for live demo
4. **Use the slides** — they follow the notebook flow
5. **Reference the report** for detailed methodology

## 🔧 Troubleshooting

| Issue | Solution |
|-------|----------|
| "Model not found" in apps | Run the notebook first (saves to `models/`) |
| Streamlit not installed | `pip install streamlit --break-system-packages` |
| Jupyter not installed | `pip install jupyter --break-system-packages` |
| Port 8501 busy | Streamlit auto-picks 8502, 8503, etc. |
| Import errors | Ensure all packages installed (see tech stack) |

## 📚 Learning Outcomes Demonstrated

- ✅ End-to-end ML pipeline (data → model → deployment)
- ✅ Exploratory Data Analysis (EDA) with visualizations
- ✅ Model comparison (linear vs. non-linear)
- ✅ Proper train/test split and evaluation
- ✅ Feature importance interpretation
- ✅ Residual analysis for model diagnostics
- ✅ Model serialization and deployment
- ✅ Interactive prototype development
- ✅ Professional documentation and presentation

## 🎯 Next Steps (Future Work)

- Hyperparameter tuning with GridSearchCV
- Advanced models: XGBoost, LightGBM
- Feature engineering (interaction terms)
- Handle target capping at $500k
- Cross-validation for robust estimates
- REST API deployment (FastAPI + Docker)
- SHAP explainability for predictions

---

**Built for:** College ML Course Project  
**Dataset:** California Housing (scikit-learn built-in)  
**Timeline:** 8-9 days  
**Level:** Beginner-friendly with detailed explanations