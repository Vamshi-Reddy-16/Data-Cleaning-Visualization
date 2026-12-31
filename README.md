# Titanic Data Cleaning & Visualization

> Prepare passenger data for analysis through cleaning, exploration and visualization.

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white) ![Pandas](https://img.shields.io/badge/Pandas-150458?style=flat-square&logo=pandas) ![Jupyter](https://img.shields.io/badge/Jupyter-F37626?style=flat-square&logo=jupyter&logoColor=white)

## Overview

Prepare passenger data for analysis through cleaning, exploration and visualization. This learning-oriented project uses a Jupyter notebook to document the workflow and its outputs.

## Workflow

1. Inspect data types, dimensions and missing values.
2. Handle missing values and remove unnecessary columns.
3. Check duplicates and summarize cleaned data.
4. Plot age, survival, class and gender distributions, box plots and correlations.

## Repository contents

| File | Purpose |
| --- | --- |
| [`DataCleaning.ipynb`](./DataCleaning.ipynb) | Notebook containing code and analysis |
| [`Titanic-Dataset.csv`](./Titanic-Dataset.csv) | Input dataset |

## Technology stack

Python, Pandas, NumPy, Matplotlib, Seaborn, Jupyter.

## Getting started

```bash
git clone https://github.com/Vamshi-Reddy-16/Data-Cleaning-Visualization.git
cd Data-Cleaning-Visualization
python -m pip install jupyter pandas numpy matplotlib seaborn
python -m jupyter notebook DataCleaning.ipynb
```

Run the notebook cells in order from the repository directory. Refer to the notebook for exact preprocessing choices and results.

## Author

[Kotha Vamshidhar Reddy](https://github.com/Vamshi-Reddy-16) · CSE (AI & ML)

## Data-quality checks

Run `python data_quality.py` to report missing values and duplicate rows, and `python validate_dataset.py` to check Titanic-specific field validity. `missingness.missingness_patterns(path)` describes which columns are missing together; it does not impute or edit the source. Run `python -m unittest discover -v` to verify the utilities.
