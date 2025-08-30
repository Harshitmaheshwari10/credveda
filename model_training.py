import sqlite3
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from xgboost import XGBClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.metrics import classification_report, roc_auc_score
import joblib
import config
import sys
import os # Explicitly import os for consistency

# New imports for additional models
import lightgbm as lgb
from catboost import CatBoostClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.svm import SVC # Support Vector Classifier
from sklearn.neural_network import MLPClassifier # Multi-layer Perceptron

def train_model():
    """Loads data, trains the specified model, and saves it."""
    valid_models = ['rf', 'xgb', 'lgbm', 'catb', 'lr', 'svm', 'mlp']
    if len(sys.argv) < 2 or sys.argv[1].lower() not in valid_models:
        print("Usage: python model_training.py [rf|xgb|lgbm|catb|lr|svm|mlp]")
        print("  rf: RandomForest")
        print("  xgb: XGBoost")
        print("  lgbm: LightGBM")
        print("  catb: CatBoost")
        print("  lr: Logistic Regression")
        print("  svm: Support Vector Machine")
        print("  mlp: Multi-layer Perceptron")
        return
    
    model_choice = sys.argv[1].lower()
    print(f"--- Starting training for {model_choice.upper()} model ---")

    try:
        conn = sqlite3.connect(config.DB_NAME)
        df = pd.read_sql_query("SELECT * FROM historical_features", conn, index_col=['Date', 'Ticker'], parse_dates=['Date'])
        print(f"Loaded {len(df)} rows from the database.")
    except Exception as e:
        print(f"Could not load data from database: {e}")
        return
    finally:
        if conn:
            conn.close()

    # --- Create the Predictive Target ---
    df['Future_Close'] = df.groupby(level='Ticker')['Close'].shift(-config.PREDICTION_HORIZON_DAYS)
    df['Future_Return'] = (df['Future_Close'] / df['Close']) - 1.0
    df['Target'] = (df['Future_Return'] > 0).astype(int) # Target: 1 if future return > 0, else 0
    df.dropna(subset=['Target'], inplace=True)

    # --- NEW: Check if DataFrame is empty after dropping NaNs ---
    if df.empty:
        print("ERROR: DataFrame is empty after creating the target. This likely means you don't have enough historical data to predict the future return. Ensure your data ingestion script has run for a long enough period (e.g., more than PREDICTION_HORIZON_DAYS).")
        return

    # --- Feature Selection and Imputation ---
    feature_cols = [col for col in config.FEATURE_COLS if col in df.columns]
    X = df[feature_cols].copy()
    y = df['Target']

    # Impute missing numerical values with median
    for col in X.columns:
        if X[col].dtype.kind in 'biufc' and X[col].isnull().any():
            median_val = X[col].median()
            X[col].fillna(median_val, inplace=True)
    # Impute any remaining NaNs (e.g., from new columns that might appear) with 0
    X.fillna(0, inplace=True)

    # --- Scale Features and Split Data ---
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)
    X_train, X_test, y_train, y_test = train_test_split(
        X_scaled, y, test_size=0.2, random_state=42, stratify=y # stratify ensures balanced splits
    )
    
    # --- Handle Class Imbalance ---
    neg_count = y_train.value_counts()[0] if 0 in y_train.value_counts() else 0
    pos_count = y_train.value_counts()[1] if 1 in y_train.value_counts() else 0
    
    # Avoid division by zero if one class is completely missing
    scale_pos_weight_val = neg_count / pos_count if pos_count > 0 else 1
    print(f"Calculated scale_pos_weight (for XGBoost/LightGBM): {scale_pos_weight_val:.2f}")

    # --- Select and train the chosen model ---
    model = None # Initialize model variable

    if model_choice == 'rf':
        print(f"Training RandomForestClassifier on {len(X_train)} samples...")
        model = RandomForestClassifier(
            n_estimators=200, 
            max_depth=10, 
            min_samples_split=5,
            min_samples_leaf=3, 
            random_state=42, 
            n_jobs=-1, 
            class_weight='balanced' # RandomForest has a direct 'balanced' option
        )
    elif model_choice == 'xgb':
        print(f"Training XGBClassifier on {len(X_train)} samples...")
        model = XGBClassifier(
            n_estimators=500,        # Increased estimators
            max_depth=7,             # Slightly deeper trees
            learning_rate=0.05,      # Smaller learning rate
            subsample=0.7,           # Use 70% of data for each tree
            colsample_bytree=0.7,    # Use 70% of features for each tree
            gamma=0.1,               # Minimum loss reduction for a split
            use_label_encoder=False, # Suppress warning
            eval_metric='logloss',   # Metric for evaluation during training
            random_state=42, 
            n_jobs=-1,
            scale_pos_weight=scale_pos_weight_val # Apply class imbalance handling
        )
    elif model_choice == 'lgbm':
        print(f"Training LightGBM Classifier on {len(X_train)} samples...")
        model = lgb.LGBMClassifier(
            n_estimators=500,
            max_depth=7,
            learning_rate=0.05,
            subsample=0.7,
            colsample_bytree=0.7,
            random_state=42,
            n_jobs=-1,
            scale_pos_weight=scale_pos_weight_val # Apply class imbalance handling
        )
    elif model_choice == 'catb':
        print(f"Training CatBoost Classifier on {len(X_train)} samples...")
        # CatBoost handles categorical features automatically, but we've already scaled numerical
        # For this setup, we treat all as numerical since they are scaled.
        model = CatBoostClassifier(
            iterations=500,
            learning_rate=0.05,
            depth=7,
            l2_leaf_reg=3, # L2 regularization
            loss_function='Logloss',
            eval_metric='AUC',
            random_seed=42,
            verbose=0, # Suppress verbose output during training
            scale_pos_weight=scale_pos_weight_val # Apply class imbalance handling
        )
    elif model_choice == 'lr':
        print(f"Training Logistic Regression on {len(X_train)} samples...")
        model = LogisticRegression(
            solver='liblinear', # Good for small datasets and L1/L2 regularization
            random_state=42,
            n_jobs=-1,
            class_weight='balanced' # Handle class imbalance
        )
    elif model_choice == 'svm':
        print(f"Training Support Vector Machine on {len(X_train)} samples...")
        # SVM can be slow on large datasets; consider a subset or different kernel if too slow
        model = SVC(
            kernel='rbf', # Radial Basis Function kernel for non-linear relationships
            C=1,          # Regularization parameter
            gamma='scale',# Kernel coefficient
            random_state=42,
            probability=True, # Needed for roc_auc_score
            class_weight='balanced' # Handle class imbalance
        )
    elif model_choice == 'mlp':
        print(f"Training Multi-layer Perceptron on {len(X_train)} samples...")
        model = MLPClassifier(
            hidden_layer_sizes=(100, 50), # Two hidden layers with 100 and 50 neurons
            activation='relu', # Rectified Linear Unit activation function
            solver='adam',     # Optimizer
            alpha=0.0001,      # L2 regularization parameter
            max_iter=300,      # Maximum number of iterations
            random_state=42,
            learning_rate_init=0.001 # Initial learning rate
        )
    
    if model is None:
        print("ERROR: Model not initialized. Check model_choice argument.")
        return

    model.fit(X_train, y_train)
    
    # --- Evaluate Model Performance ---
    y_pred = model.predict(X_test)
    
    # For models that don't support predict_proba (like some SVM configs), handle gracefully
    if hasattr(model, "predict_proba"):
        y_pred_proba = model.predict_proba(X_test)[:, 1] # Probability of the positive class
        roc_auc = roc_auc_score(y_test, y_pred_proba)
    else:
        y_pred_proba = None
        roc_auc = "N/A (predict_proba not available)"

    accuracy = model.score(X_test, y_test)
    
    print(f"\n--- Model Evaluation for {model_choice.upper()} ---")
    print(f"Test Accuracy: {accuracy:.2%}")
    print(f"ROC-AUC Score: {roc_auc}" if y_pred_proba is not None else "ROC-AUC Score: N/A")
    print("\nClassification Report:")
    print(classification_report(y_test, y_pred))

    # --- Save model with a specific name ---
    model_filename = f'model_{model_choice}.joblib'
    scaler_filename = f'scaler_{model_choice}.joblib'
    features_filename = f'feature_cols_{model_choice}.joblib'
    
    joblib.dump(model, model_filename)
    joblib.dump(scaler, scaler_filename)
    joblib.dump(feature_cols, features_filename)
    print(f"\nModel saved as {model_filename}, scaler as {scaler_filename}, and features as {features_filename}.")

if __name__ == "__main__":
    train_model()
