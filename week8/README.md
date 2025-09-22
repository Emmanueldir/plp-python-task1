# Simple Exploratory Data Analysis

This project is a hands-on exercise to practice basic data analysis skills.  
The workflow includes loading, exploring, cleaning, and visualizing the `metadata.csv` dataset using Python.  

---

## Tools & Dependencies
- Python (Jupyter Notebook)
- Libraries: `pandas`, `matplotlib`

---

## Steps

### Step 1: Data Loading & Inspection
- Import all required libraries.  
- Read the CSV file and inspect the dataset.  

```python
import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv('metadata.csv', encoding='utf-8', encoding_errors='replace')

```

### Step 2: Data Exploration
- Convert date columns to datetime format
- Extract year from publication date for time-based analysis
- Create new columns if needed (e.g., abstract word count)

### Step 3: Data Cleaning
- Count papers by publication year
- Identify top journals publishing COVID-19 research
- Find most frequent words in titles (using simple word frequency)

### Step 4: Data Visualization
- Plot number of publications over time
- Create a bar chart of top publishing journals
- Generate a word cloud of paper titles
- Plot distribution of paper counts by source

## Dataset
The dataset used is `metadata.csv`, sourced from Kaggle:
COVID-19 Open Research Dataset Challenge [https://www.kaggle.com/datasets/allen-institute-for-ai/CORD-19-research-challenge?select=metadata.csv]