"""
House Price Prediction - Streamlit Web App
==========================================
A simple web interface for predicting house prices.
Run: streamlit run streamlit_app.py
"""

from pathlib import Path

import streamlit as st
import pandas as pd
import joblib

PROJECT_ROOT = Path(__file__).resolve().parent.parent
MODEL_DIR = PROJECT_ROOT / 'models'

# Page configuration
st.set_page_config(
    page_title="House Price Predictor",
    page_icon="🏠",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 1rem;
    }
    .sub-header {
        font-size: 1.2rem;
        color: #666;
        text-align: center;
        margin-bottom: 2rem;
    }
    .prediction-box {
        background-color: #f0f2f6;
        padding: 1.5rem;
        border-radius: 10px;
        text-align: center;
        margin: 1rem 0;
    }
    .metric-box {
        background-color: white;
        padding: 1rem;
        border-radius: 8px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        text-align: center;
    }
</style>
""", unsafe_allow_html=True)

@st.cache_resource
def load_model():
    """Load the trained model and scaler from the project models directory."""
    model_path = MODEL_DIR / 'best_model.pkl'
    scaler_path = MODEL_DIR / 'scaler.pkl'

    if not model_path.exists() or not scaler_path.exists():
        return None, None

    try:
        model = joblib.load(model_path)
        scaler = joblib.load(scaler_path)
        return model, scaler
    except (FileNotFoundError, OSError):
        return None, None

# Feature information
FEATURE_INFO = {
    'MedInc': {'label': 'Median Income (in $10k)', 'min': 0.5, 'max': 15.0, 'default': 3.87, 'help': 'Median income in the block group'},
    'HouseAge': {'label': 'House Age (years)', 'min': 1.0, 'max': 52.0, 'default': 28.6, 'help': 'Median house age in the block'},
    'AveRooms': {'label': 'Average Rooms per Household', 'min': 0.5, 'max': 140.0, 'default': 5.43, 'help': 'Average number of rooms per household'},
    'AveBedrms': {'label': 'Average Bedrooms per Household', 'min': 0.3, 'max': 35.0, 'default': 1.10, 'help': 'Average number of bedrooms per household'},
    'Population': {'label': 'Population', 'min': 3.0, 'max': 35682.0, 'default': 1425.5, 'help': 'Total population in the block group'},
    'AveOccup': {'label': 'Average Occupancy', 'min': 0.5, 'max': 1200.0, 'default': 3.07, 'help': 'Average household occupancy'},
    'Latitude': {'label': 'Latitude', 'min': 32.5, 'max': 42.0, 'default': 35.6, 'help': 'Geographic latitude'},
    'Longitude': {'label': 'Longitude', 'min': -124.5, 'max': -114.0, 'default': -119.6, 'help': 'Geographic longitude'},
}

def predict_price(model, features):
    """Make a prediction using the saved model with the project feature order."""
    ordered_features = {feature: float(features.get(feature, info['default'])) for feature, info in FEATURE_INFO.items()}
    feature_df = pd.DataFrame([ordered_features], columns=list(FEATURE_INFO))
    prediction = model.predict(feature_df)[0]
    return float(prediction) * 100000  # Convert to dollars

# --- Main App ---
st.markdown('<h1 class="main-header">🏠 House Price Predictor</h1>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">Predict California house prices using Machine Learning</p>', unsafe_allow_html=True)

# Load model
model, scaler = load_model()

if model is None:
    st.error("""
    ❌ **Model not found!**

    Please run the Jupyter notebook first to train and save the model:
    1. Open `notebook/house_price_prediction.ipynb`
    2. Run all cells
    3. The model will be saved to `models/best_model.pkl`

    Then refresh this page.
    """)
    st.stop()

st.success("✅ Model loaded successfully! (Random Forest Regressor)")

# Sidebar for inputs
st.sidebar.header("📋 Enter House Features")
st.sidebar.markdown("Adjust the sliders or enter values manually:")

# Input form
features = {}
col1, col2 = st.columns(2)

# Split features into two columns
feature_items = list(FEATURE_INFO.items())
mid = len(feature_items) // 2

for i, (feature, info) in enumerate(feature_items):
    target_col = col1 if i < mid else col2
    with target_col:
        features[feature] = st.slider(
            info['label'],
            min_value=float(info['min']),
            max_value=float(info['max']),
            value=float(info['default']),
            step=0.1 if feature != 'Population' else 10.0,
            help=info['help']
        )

# Prediction button
st.markdown("---")
col_btn1, col_btn2, col_btn3 = st.columns([1, 2, 1])
with col_btn2:
    predict_clicked = st.button("🔮 Predict Price", type="primary", use_container_width=True)

# Make prediction
if predict_clicked:
    with st.spinner("Predicting..."):
        price = predict_price(model, features)

    # Display result
    st.markdown(f"""
    <div class="prediction-box">
        <h2 style="color: #1f77b4; margin: 0;">Predicted Price</h2>
        <h1 style="color: #2ca02c; margin: 0.5rem 0;">${price:,.0f}</h1>
        <p style="color: #666; margin: 0;">(Model output: ${price/100000:.2f} in $100k units)</p>
    </div>
    """, unsafe_allow_html=True)

    # Confidence interval
    rmse = 0.55  # Approximate RMSE
    lower = (price/100000 - 1.96*rmse) * 100000
    upper = (price/100000 + 1.96*rmse) * 100000

    col_low, col_high = st.columns(2)
    with col_low:
        st.metric("📉 Lower Bound (95% CI)", f"${lower:,.0f}")
    with col_high:
        st.metric("📈 Upper Bound (95% CI)", f"${upper:,.0f}")

    # Feature importance
    st.markdown("---")
    st.subheader("📊 Feature Importance (Random Forest)")

    # Get feature importance from model
    importance_df = pd.DataFrame({
        'Feature': list(FEATURE_INFO),
        'Importance': model.feature_importances_
    }).sort_values('Importance', ascending=True)

    # Bar chart
    fig_importance = importance_df.set_index('Feature').plot(kind='barh', figsize=(8, 5), legend=False, color='#1f77b4')
    plt = st.pyplot(fig_importance.figure)

# Show input summary
with st.expander("📋 View Input Summary"):
    input_df = pd.DataFrame([features])
    input_df.index = ['Value']
    st.dataframe(input_df.T, use_container_width=True)

# About section
with st.expander("ℹ️ About This Model"):
    st.markdown("""
    **Model:** Random Forest Regressor (100 trees)

    **Dataset:** California Housing (20,640 samples, 8 features)

    **Features:**
    - **MedInc**: Median income in block group
    - **HouseAge**: Median house age
    - **AveRooms**: Average rooms per household
    - **AveBedrms**: Average bedrooms per household
    - **Population**: Block group population
    - **AveOccup**: Average household occupancy
    - **Latitude/Longitude**: Geographic coordinates

    **Performance:**
    - R² Score: ~0.80 (80% of variance explained)
    - RMSE: ~$55,000

    **Note:** This is a prototype for educational purposes. Real estate pricing involves many more factors.
    """)

# Footer
st.markdown("---")
st.markdown(
    "<p style='text-align: center; color: #888;'>"
    "House Price Prediction Project | Built with Streamlit & scikit-learn"
    "</p>",
    unsafe_allow_html=True
)