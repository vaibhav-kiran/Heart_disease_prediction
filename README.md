# Heart Disease Prediction

## Overview

This repository contains a Python-based heart disease classification model using the UCI Heart Disease dataset (`heart.csv`).
The model is built with `scikit-learn` and demonstrates:

- Data loading and preprocessing
- Training logistic regression
- Train/test split
- Accuracy evaluation
- Basic visualization

## Repository Structure

- `heart.csv` — dataset file
- `train.py` — script that trains a logistic regression classifier
- `analysis.ipynb` — exploratory analysis notebook
- `training_model.ipynb` — notebook with model training workflow
- `training_model_best_feature.ipynb` — notebook with best-feature selection/experiments

## Requirements

- Python 3.8+
- Packages:
  - `pandas`
  - `numpy`
  - `scikit-learn`
  - `matplotlib`

### Install (recommended in virtualenv)

```bash
cd /Users/vaibhavkiran/Downloads/vs_code/Heart_disease_prediction
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install pandas numpy scikit-learn matplotlib
```

## Usage

Run training with:

```bash
python train.py
```

Expected output example:

```
Train: 0.85
Test: 0.83
```

`train.py` also generates one scatter plot (`cp` vs `trestbps`) using `matplotlib`.

## Data and Target

- Features are all columns except `num`
- Target column is `num` (heart disease presence/absence)

## Improvements (suggested)

1. Add preprocessing for scaling, missing values, outliers
2. Use cross-validation (`GridSearchCV`) for hyperparameter tuning
3. Save final model with `joblib` or `pickle`
4. Add test script to evaluate new patients
5. Create a CLI or web app for user input prediction

## Git push checklist

```bash
git add README.md
git commit -m "Add project README"
git push origin main
```

## Contact

- Project authored by: Vaibhav Kiran
- Based on standard heart disease dataset machine learning pipeline
