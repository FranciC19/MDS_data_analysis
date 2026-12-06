# Interpretable Machine Learning for Clinical Data Analysis: Myelodysplastic Syndromes (MDS)

[![Python](https://img.shields.io/badge/Python-3.12-blue.svg)](https://www.python.org/)
[![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-ML-orange.svg)](https://scikit-learn.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](https://opensource.org/licenses/MIT)

## Project Overview
This project develops an interpretable Machine Learning pipeline to distinguish **Myelodysplastic Syndromes (MDS)** from normal physiological aging (*inflammaging*) using clinical blood parameters and inflammatory cytokine profiles[cite: 2, 6].

Developed within the **AIRC Research Program** (*"Senectus ipsa morbus est? How to distinguish inflammaging from clonal myelodysplastic syndromes"*), in collaboration with the **Global Optimization Laboratory (GOL)** at the **University of Florence (DINFO)** and the **MDS Unit at Careggi University Hospital**.

> **Clinical Goal:** Provide physicians with transparent, visually interpretable decision rules (Stable Decision Trees) rather than "black-box" predictors, discovering novel correlations between cytokines and MDS beyond standard hematological markers[cite: 6, 8, 9, 10].

📄 **Full Documentation:** For an in-depth explanation of the clinical background, statistical methodology, tree visualizations, and experimental findings, please read the full technical report in [`docs/ending_report.pdf`](docs/ending_report.pdf)[cite: 4].

---

## Key Results & Clinical Insights
To ensure clinical reliability on small medical cohorts, **Stable Decision Trees** (Bertsimas & Digalakis Jr., 2023) were trained via Pareto-optimal selection (balancing ROC-AUC and structural tree stability) across the full cohort and sex-stratified subgroups[cite: 2, 10]:

| Cohort | Selected Features | Train / Test Split | Test Accuracy | Key Clinical Split Rule |
| :--- | :--- | :---: | :---: | :--- |
| **Overall Dataset** | `X_MCV`, `CXCL7`, `X_N_LIN` | 188 / 48 | **83.3%** | `X_MCV <= 98.4` & `CXCL7 <= 1.40e6` |
| **Male Cohort** | `X_MCV`, `CXCL7`, `CXCL4` | 105 / 27 | **81.5%** | `CXCL7 <= 1.41e6` & `X_MCV <= 100.4` |
| **Female Cohort** | `X_MCV`, `CXCL4`, `X_N_MON` | 83 / 21 | **76.2%** | `X_MCV <= 93.8` & `CXCL4 <= 2.61e6` |[cite: 9, 10, 11, 12]

* **Sex-Specific Biomarkers:** While `X_MCV` (Mean Corpuscular Volume) and `CXCL7` drive classification in the overall and male cohorts, `CXCL4` emerges as a primary discriminator in female patients.
* **Model Interpretability & Generalization:** Trees were constrained to a maximum depth of 2 to prevent overfitting on limited clinical samples while maintaining ~80% test accuracy[cite: 10].

---

## Repository Structure

```text
├── notebooks/
│   ├── 01_data_cleaning_and_analysis.ipynb   # Data preprocessing, harmonization, EDA & outlier handling
│   └── 02_features_selection_and_ML.ipynb    # Distribution shift check, feature selection & Stable DT training
├── stable_trees/
│   └── stable_tree_selection.py              # Custom optimization module for Stable Decision Trees
├── docs/
│   └── ending_report.pdf                     # Full technical & clinical methodology report (with tree plots)
├── requirements.txt                          # Python dependencies
├── .gitignore                                # Excludes raw clinical datasets and cache files
└── README.md
```[cite: 1, 2, 4]

---

## Methodology Pipeline

### 1. Data Cleaning & Harmonization (`01_data_cleaning_and_analysis.ipynb`)
* **Dataset:** 236 cleaned patient records (119 Healthy controls, 117 MDS patients; 132 males, 104 females) across 71 initial clinical and cytokine features.
* **Lab Assay Harmonization:** Normalized `X_LDH` and `X_PALK` values against patient-specific `[min, max]` clinical reference ranges to resolve inter-laboratory scale discrepancies.
* **Quality Control:** Removed 4 mislabeled samples identified with medical staff, corrected data-entry anomalies, dropped redundant relative percentage features (`X_P_*`), and verified class balance[cite: 1, 6, 8].

### 2. Feature Selection & Modeling (`02_features_selection_and_ML.ipynb`)
* **Distribution Shift Analysis:** Applied the **Mann-Whitney U test** between the initial training sheets and the blind test sheet, identifying significant distribution shifts (e.g., `S100A8`) and reconstructing a stratified 80/20 train-test split.
* **Domain-Guided Filtering:** Excluded dominant standard blood markers (`X_HB`, `X_RBC`, `X_WBC`, `X_EPO`, `X_PIAST`, etc.) already known to clinicians in order to uncover novel cytokine relationships.
* **Two-Stage Feature Selection:**
  1. **Random Forest Importance (MDI):** Filtered out low-relevance noise features.
  2. **Forward Sequential Feature Selection:** Iteratively selected the optimal compact feature subset maximizing cross-validated ROC-AUC.
* **Stable Decision Trees:** Generated candidate trees across multiple bootstrap/validation splits (`rand_list`), evaluated structural tree distance against predictive performance, and extracted the optimal **Pareto-efficient** tree[cite: 2].

---

## Getting Started

### Prerequisites
* Python 3.10+ (tested on Python 3.12.4)[cite: 1, 2]
* **Note on `gurobipy`:** The Stable Decision Tree optimization routine inside `stable_trees/` requires a valid Gurobi Optimizer license (free academic licenses are available via [Gurobi](https://www.gurobi.com/))[cite: 2, 3].
* **Note on Clinical Data:** Raw patient files (`Risultati_citochine_120Vs120_ordered.xlsx` and `cleaned_data.xlsx`) are omitted from this repository to comply with patient privacy and hospital data governance. For detailed dataset statistics, visualizations, and full results, please refer to [`docs/ending_report.pdf`](docs/ending_report.pdf)[cite: 1, 2, 4].

### Installation
1. Clone the repository:
   ```bash
   git clone [https://github.com/](https://github.com/)<your-username>/<repo-name>.git
   cd <repo-name>
