# DecodeLabs Project 3: AI Recommendation Logic 🚀

Welcome to the team! This repository contains the solution for **Project 3: AI Recommendation Logic** as part of the DecodeLabs Artificial Intelligence Industrial Training Kit (Batch 2026).

## 📌 Project Overview
This project focuses on the personalization phase of AI: **Pattern Alignment**. Rather than relying on complex neural networks right away, this project demonstrates the fundamental art of matching user profiles with item attributes using pure mathematical similarity logic.

The goal is to bridge the gap between raw user data and relevant content through structured algorithmic logic, creating a digital engine that understands user intent with absolute precision.

## ⚙️ How the Engine Works
The recommendation engine follows a strict **Input-Process-Output** model and relies entirely on **Content-Based Filtering**:

1. **Input (User State):** 
   - Captures explicit user choices/interests via terminal input.
2. **Process (Similarity Logic):** 
   - **Vector Mapping:** Transforms text data into numerical arrays (vectors).
   - **TF-IDF Weighting:** Upgrades simple binary overlap (Jaccard similarity) by computing *Term Frequency-Inverse Document Frequency*. This mathematically penalizes generic, high-frequency words and rewards highly specific descriptive tags.
   - **Cosine Similarity:** Calculates the mathematical distance/angle between the user's input vector and the item vectors in the knowledge base.
3. **Output (Top-N List):** 
   - Generates a sorted, truncated collection of the highest-scoring matches to prevent information overload.

## 🛠️ How to Run the Project
This project is built purely in Python, utilizing standard mathematical libraries to demonstrate core logic without relying on black-box machine learning packages.

### Prerequisites
- Python 3.x must be installed on your system.

### Execution Steps
1. Open your terminal (e.g., in VS Code).
2. Navigate to the project directory.
3. Run the following command:
   ```bash
   python recommendation_engine.py
   ```
4. When prompted, enter your interests (e.g., `python, ai, machine learning`) and press **Enter**.
5. The engine will calculate the TF-IDF weightings and return your Top 3 personalized recommendations along with their mathematical similarity match percentage!

## 🎓 Qualification Criteria Met
- [x] Take user input (choices or interests)
- [x] Match preferences using logic or similarity
- [x] Display recommended items
- [x] Demonstrated Logic building, pattern matching, and recommendation concepts

---
*Powered by DecodeLabs - Industrial Training Kit (Batch 2026)*
