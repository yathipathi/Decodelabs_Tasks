# Iris Data Classification (KNN)

This project classifies Iris flowers into three species (Setosa, Versicolor, and Virginica) based on their sepal and petal measurements using a K-Nearest Neighbors (KNN) Machine Learning model.

## Features
- **Data Exploration**: Automatically summarizes the dataset and provides a statistical breakdown.
- **Auto-Tuning Model**: Automatically tunes the `K` hyperparameter to find the optimal model accuracy.
- **Visualizations**: Automatically generates charts (`confusion_matrix.png` and `k_tuning_curve.png`) when run.
- **Interactive Prediction**: Supports predicting species for custom sepal and petal measurements.

## Requirements

Before running the code, make sure you have Python installed and install the required dependencies globally:

```powershell
pip install numpy pandas matplotlib seaborn scikit-learn
```

## How to Run

1. Open your terminal.
2. Navigate to the project directory (if you are not already in it):
   ```powershell
   cd internship2
   ```
3. Run the python script:
   ```powershell
   python classify_iris.py
   ```

## Output
When you run the script, you will see a detailed log in the terminal showing the data split, standard scaling process, hyperparameter tuning results, and the final classification report (Precision, Recall, F1-Score).
