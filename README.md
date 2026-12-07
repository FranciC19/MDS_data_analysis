# Interpretable Machine Learning for Clinical Data Analysis: Myelodysplastic Syndromes (MDS)

[![Python](https://img.shields.io/badge/Python-3.12-blue.svg)](https://www.python.org/)
[![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-ML-orange.svg)](https://scikit-learn.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](https://opensource.org/licenses/MIT)

## Project Overview
This project develops an interpretable Machine Learning pipeline to distinguish **Myelodysplastic Syndromes (MDS)** from normal physiological aging (*inflammaging*) using clinical blood parameters and inflammatory cytokine profiles.

Developed within the **AIRC Research Program** (*"Senectus ipsa morbus est? How to distinguish inflammaging from clonal myelodysplastic syndromes"*), in collaboration with the **Global Optimization Laboratory (GOL)** at the **University of Florence (DINFO)** and the **MDS Unit at Careggi University Hospital**.

**Clinical Goal:** Provide physicians with transparent, visually interpretable decision rules (Stable Decision Trees) rather than "black-box" predictors, discovering novel correlations between cytokines and MDS beyond standard hematological markers.

**Reusable Code for Tabular Clinical Data:** These files are shared to be helpful to anyone working on similar tabular clinical/medical datasets. In particular, the repository includes an implementation, used in `02_features_selection_and_ML.ipynb` and written in the `stable_trees/` module, of the **Stable Decision Trees** methodology introduced by [1]. Even though the raw patient dataset cannot be distributed, the pipeline and stable trees code can serve as a practical starting point or reference for tabular medical data analysis.

**Documentation:** For a complete overview of the clinical context, methodology, tree visualizations, and experimental findings, please refer to the technical report in [`docs/ending_report.pdf`](docs/ending_report.pdf).

---

## References
[1] Dimitris Bertsimas and Vassilis Digalakis Jr. "Improving Stability in Decision Tree Models". In: *arXiv preprint arXiv:2305.17299* (2023). Available at: https://arxiv.org/abs/2305.17299
