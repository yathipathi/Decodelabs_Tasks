import os
import sys
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Scikit-Learn imports
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

def main():
    print("=" * 70)
    print("      DECODELABS - INDUSTRIAL TRAINING KIT (BATCH 2026)")
    print("      PROJECT 2: DATA CLASSIFICATION USING AI (KNN)")
    print("=" * 70)
    print("\n[STEP 1] Loading and understanding the Iris dataset...")
    
    # Load Iris dataset
    iris = load_iris()
    X = iris.data
    y = iris.target
    feature_names = iris.feature_names
    target_names = iris.target_names

    # Convert to pandas DataFrame for exploration
    df = pd.DataFrame(X, columns=feature_names)
    df['species'] = [target_names[i] for i in y]
    
    print(f"Dataset Loaded Successfully!")
    print(f"- Total Samples: {df.shape[0]} (balanced across species)")
    print(f"- Dimensionality (Features): {df.shape[1] - 1} features")
    print(f"- Features: {', '.join(feature_names)}")
    print(f"- Classes (Target): {', '.join(target_names)}")
    
    print("\n--- First 5 Rows of the Dataset ---")
    print(df.head())
    
    print("\n--- Statistical Summary of Features ---")
    print(df.describe().round(3))
    
    print("\n--- Class Distribution Check ---")
    class_counts = df['species'].value_counts()
    for species, count in class_counts.items():
        print(f"  * {species}: {count} samples")

    # [STEP 2] Shuffle and Split the data into Training and Testing sets
    print("\n[STEP 2] Splitting data into Training (80%) and Testing (20%) sets...")
    # Shuffle is enabled by default in train_test_split. 
    # random_state is set to 42 for reproducibility.
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y, shuffle=True
    )
    print(f"- Training set shape: Features {X_train.shape}, Labels {y_train.shape}")
    print(f"- Testing set shape:  Features {X_test.shape}, Labels {y_test.shape}")

    # [STEP 3] Standard Scaling
    print("\n[STEP 3] Standard Scaling the features (Mean = 0, Variance = 1)...")
    scaler = StandardScaler()
    
    # Fit the scaler on training features ONLY, and transform both train and test sets
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    # Demonstrate scaled values
    scaled_df_sample = pd.DataFrame(X_train_scaled[:3], columns=feature_names)
    print("--- Scaled training samples sample (First 3 rows) ---")
    print(scaled_df_sample.round(4))
    print(f"Scaled Mean (approx 0): {X_train_scaled.mean(axis=0).round(4)}")
    print(f"Scaled Std Dev (approx 1): {X_train_scaled.std(axis=0).round(4)}")

    # [STEP 4] K-Nearest Neighbors: Tuning K
    print("\n[STEP 4] Tuning hyperparameter K (from K=1 to K=20)...")
    k_values = list(range(1, 21))
    error_rates = []
    accuracies = []

    for k in k_values:
        knn = KNeighborsClassifier(n_neighbors=k)
        knn.fit(X_train_scaled, y_train)
        y_pred_k = knn.predict(X_test_scaled)
        
        acc = accuracy_score(y_test, y_pred_k)
        error = 1.0 - acc
        
        accuracies.append(acc)
        error_rates.append(error)
        print(f"  * K = {k:02d} | Test Accuracy: {acc*100:6.2f}% | Test Error Rate: {error*100:6.2f}%")

    # Programmatic selection of optimal K
    # We look for the minimum error rate. 
    # To break ties, we prefer odd numbers (to avoid voting ties) and smaller K values (simpler models)
    min_error = min(error_rates)
    best_k_candidates = [k_values[i] for i, err in enumerate(error_rates) if err == min_error]
    
    # Pick the first odd candidate if available, otherwise pick the first candidate
    odd_candidates = [k for k in best_k_candidates if k % 2 != 0]
    optimal_k = odd_candidates[0] if odd_candidates else best_k_candidates[0]
    
    print(f"\n--> Programmatic selection: Optimal K = {optimal_k} (with minimum error rate of {min_error*100:.2f}%)")

    # Plot the tuning curve and save it
    plt.figure(figsize=(10, 5))
    plt.plot(k_values, error_rates, color='darkblue', linestyle='dashed', marker='o',
             markerfacecolor='red', markersize=8)
    plt.title('Error Rate vs. K Value')
    plt.xlabel('K Value')
    plt.ylabel('Error Rate (1 - Accuracy)')
    plt.xticks(k_values)
    plt.grid(True, linestyle='--', alpha=0.6)
    
    # Highlight the optimal K
    plt.axvline(x=optimal_k, color='green', linestyle=':', label=f'Optimal K = {optimal_k}')
    plt.legend()
    
    tuning_plot_path = 'k_tuning_curve.png'
    plt.savefig(tuning_plot_path, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"- Saved tuning curve plot to '{tuning_plot_path}'")

    # [STEP 5] Train and Predict with optimal K
    print(f"\n[STEP 5] Training final KNN Classifier with optimal K = {optimal_k}...")
    final_knn = KNeighborsClassifier(n_neighbors=optimal_k)
    final_knn.fit(X_train_scaled, y_train)
    y_pred = final_knn.predict(X_test_scaled)

    # [STEP 6] Detailed Model Evaluation
    print("\n[STEP 6] Detailed Model Evaluation...")
    final_acc = accuracy_score(y_test, y_pred)
    print(f"Final Model Accuracy: {final_acc*100:.2f}%")
    
    # Multi-class Confusion Matrix calculation
    conf_mat = confusion_matrix(y_test, y_pred)
    print("\n--- Confusion Matrix (3x3) ---")
    print(conf_mat)

    # Calculate One-vs-Rest TP, FP, FN, TN for each class
    print("\n--- Detailed Diagnostic Metrics per Class ---")
    for i, class_name in enumerate(target_names):
        tp = conf_mat[i, i]
        fp = conf_mat[:, i].sum() - tp
        fn = conf_mat[i, :].sum() - tp
        tn = conf_mat.sum() - (tp + fp + fn)
        
        print(f"\nSpecies: {class_name.upper()}")
        print(f"  * True Positives (TP): {tp} (Correctly classified)")
        print(f"  * False Positives (FP): {fp} (False alarms - other species classified as {class_name})")
        print(f"  * False Negatives (FN): {fn} (Missed detections - {class_name} classified as others)")
        print(f"  * True Negatives (TN): {tn} (Correctly rejected)")

    # Classification Report (Precision, Recall, F1-Score)
    print("\n--- Classification Report ---")
    report = classification_report(y_test, y_pred, target_names=target_names)
    print(report)

    # F1 Score explanation as requested in the slides
    print("NOTE: F1-Score is the Harmonic Mean of Precision and Recall.")
    print("      It balances the trade-off between Precision (exactness) and Recall (completeness).")
    print("      Formula: F1 = 2 * (Precision * Recall) / (Precision + Recall)")

    # Plot Confusion Matrix Heatmap
    plt.figure(figsize=(7, 5))
    sns.heatmap(conf_mat, annot=True, fmt='d', cmap='Blues',
                xticklabels=target_names, yticklabels=target_names)
    plt.title('Confusion Matrix Heatmap')
    plt.ylabel('Actual Species')
    plt.xlabel('Predicted Species')
    
    heatmap_plot_path = 'confusion_matrix.png'
    plt.savefig(heatmap_plot_path, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"\n- Saved Confusion Matrix Heatmap to '{heatmap_plot_path}'")

    # [STEP 7] Interactive Custom Prediction Mode
    print("\n" + "=" * 70)
    print("       STEP 7: INTERACTIVE CUSTOM PREDICTION MODE")
    print("=" * 70)
    print("Enter custom measurement values to predict the Iris species.")
    print("Press Ctrl+C, enter 'exit'/'quit', or enter empty inputs to exit.")
    
    # We will wrap in a try-except to handle non-interactive or interrupted shells gracefully.
    # If standard input is not a TTY (interactive terminal), we skip interactive input to avoid blocking.
    if not sys.stdin.isatty():
        print("\n[INFO] Non-interactive environment detected. Making predictions on pre-defined samples...")
        sample_inputs = [
            [5.1, 3.5, 1.4, 0.2],  # Expected Setosa
            [6.0, 2.9, 4.5, 1.5],  # Expected Versicolor
            [6.9, 3.1, 5.4, 2.1]   # Expected Virginica
        ]
        for s_idx, sample in enumerate(sample_inputs):
            # Scale sample input
            sample_scaled = scaler.transform([sample])
            pred_class = final_knn.predict(sample_scaled)[0]
            pred_prob = final_knn.predict_proba(sample_scaled)[0]
            pred_name = target_names[pred_class]
            
            print(f"\nSample {s_idx + 1}: Sepal={sample[0]}cm, {sample[1]}cm | Petal={sample[2]}cm, {sample[3]}cm")
            print(f"  -> Predicted Species: {pred_name.upper()} (Confidence: {pred_prob[pred_class]*100:.1f}%)")
        print("\nAll tasks completed successfully. Project 2 Milestone Unlocked!")
        return

    try:
        while True:
            print("\n" + "-" * 40)
            sepal_len_str = input("Enter Sepal Length (cm) [e.g., 5.1]: ").strip()
            if not sepal_len_str or sepal_len_str.lower() in ['exit', 'quit']:
                break
            sepal_wid_str = input("Enter Sepal Width (cm)  [e.g., 3.5]: ").strip()
            if not sepal_wid_str or sepal_wid_str.lower() in ['exit', 'quit']:
                break
            petal_len_str = input("Enter Petal Length (cm) [e.g., 1.4]: ").strip()
            if not petal_len_str or petal_len_str.lower() in ['exit', 'quit']:
                break
            petal_wid_str = input("Enter Petal Width (cm)  [e.g., 0.2]: ").strip()
            if not petal_wid_str or petal_wid_str.lower() in ['exit', 'quit']:
                break
            
            try:
                custom_input = [
                    float(sepal_len_str),
                    float(sepal_wid_str),
                    float(petal_len_str),
                    float(petal_wid_str)
                ]
            except ValueError:
                print("[ERROR] Invalid input. Please enter numeric values.")
                continue

            # Scale and predict
            custom_input_scaled = scaler.transform([custom_input])
            pred_class = final_knn.predict(custom_input_scaled)[0]
            pred_prob = final_knn.predict_proba(custom_input_scaled)[0]
            pred_name = target_names[pred_class]

            print("\n--- Prediction Result ---")
            print(f"Predicted Species: {pred_name.upper()}")
            print(f"Class Confidence Details:")
            for c_idx, name in enumerate(target_names):
                print(f"  * {name.capitalize()}: {pred_prob[c_idx]*100:.1f}%")
                
    except (KeyboardInterrupt, EOFError):
        print("\nExiting interactive mode...")
    
    print("\n" + "=" * 70)
    print("Project 2 Milestone Complete! All metrics, logs, and plots successfully generated.")
    print("=" * 70)

if __name__ == "__main__":
    main()
