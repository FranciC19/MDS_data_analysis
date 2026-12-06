# Interpretable Machine Learning for Clinical Data Analysis: Myelodysplastic Syndromes (MDS)

[![Python](https://img.shields.io/badge/Python-3.12-blue.svg)](https://www.python.org/)
[![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-ML-orange.svg)](https://scikit-learn.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](https://opensource.org/licenses/MIT)

## Project Overview
This project develops an interpretable Machine Learning pipeline to distinguish **Myelodysplastic Syndromes (MDS)** from normal physiological aging (*inflammaging*) using clinical blood parameters and inflammatory cytokine profiles.

Developed within the **AIRC Research Program** (*"Senectus ipsa morbus est? How to distinguish inflammaging from clonal myelodysplastic syndromes"*), in collaboration with the **Global Optimization Laboratory (GOL)** at the **University of Florence (DINFO)** and the **MDS Unit at Careggi University Hospital**.

> **Clinical Goal:** Provide physicians with transparent, visually interpretable decision rules (Stable Decision Trees) rather than "black-box" predictors, discovering novel correlations between cytokines and MDS beyond standard hematological markers.

---

## Key Results & Clinical Insights
To ensure clinical reliability on small medical cohorts, **Stable Decision Trees** (Bertsimas & Digalakis Jr., 2023) were trained via Pareto-optimal selection (balancing ROC-AUC and structural tree stability) across the full cohort and sex-stratified subgroups:

| Cohort | Selected Features | Train / Test Split | Test Accuracy | Key Clinical Split Rule |
| :--- | :--- | :---: | :---: | :--- |
| **Overall Dataset** | `X_MCV`, `CXCL7`, `X_N_LIN` | 188 / 48 | **83.3%** | `X_MCV <= 98.4` & `CXCL7 <= 1.40e6` |
| **Male Cohort** | `X_MCV`, `CXCL7`, `CXCL4` | 105 / 27 | **81.5%** | `CXCL7 <= 1.41e6` & `X_MCV <= 100.4` |
| **Female Cohort** | `X_MCV`, `CXCL4`, `X_N_MON` | 83 / 21 | **76.2%** | `X_MCV <= 93.8` & `CXCL4 <= 2.61e6` |

* **Sex-Specific Biomarkers:** While `X_MCV` (Mean Corpuscular Volume) and `CXCL7` drive classification in the overall and male cohorts, `CXCL4` emerges as a primary discriminator in female patients.
* **Model Interpretability & Generalization:** Trees were constrained to a maximum depth of 2 to prevent overfitting on limited clinical samples while maintaining ~80% test accuracy.

---

## Repository Structure

```text
├── notebooks/
│   ├── 01_data_cleaning_and_analysis.ipynb   # Data preprocessing, harmonization, EDA & outlier handling
│   └── 02_features_selection_and_ML.ipynb    # Distribution shift check, feature selection & Stable DT training
├── docs/
│   └── ending_report.pdf                     # Full technical & clinical methodology report
├── requirements.txt                          # Python dependencies
├── .gitignore                                # Excludes raw clinical datasets and checkpoints
└── README.md
