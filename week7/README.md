# Simple Exploratory Data Analysis

This project is a hands-on exercise to practice basic data analysis skills.  
The workflow includes loading, exploring, cleaning, and visualizing the `bi.csv` dataset using Python.  

---

## Tools & Dependencies
- Python (Jupyter Notebook)
- Libraries: `pandas`, `numpy`, `matplotlib`

---

## Steps

### Step 1: Data Loading & Inspection
- Import all required libraries.  
- Read the CSV file and inspect the dataset.  

```python
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv('bi.csv', encoding='utf-8', encoding_errors='replace')

```

### Step 2: Data Exploration
- Compute basic statistics of numerical columns.
- Perform groupings and aggregations on categorical columns.

### Step 3: Data Cleaning & Visualization
- Handle inconsistent or missing values.
- Visualize trends, patterns, and relationships using multiple plots.

## Dataset
The dataset used is `bi.csv`, sourced from Kaggle:
Intro to Data Cleaning, EDA, and Machine Learning [https://www.kaggle.com/datasets/walekhwatlphilip/intro-to-data-cleaning-eda-and-machine-learning]