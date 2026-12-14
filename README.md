# Agentic Stress Monitoring System

Multi-agent Agentic AI system for personalised stress monitoring from wearable heart-rate (HR) and respiratory-rate (RR) signals, with leakage-free evaluation.

**BS AI Final Year Project — Bacha Khan University Charsadda**

## Overview

This project reproduces and extends the research workflow of the base paper
*"Agentic AI System for Stress Monitoring: A Multi-agent Healthcare Crew"*
(Iqbal, Curry & Ullah, University of Galway, 2026) using the open
**Stress-Predict dataset** (35 participants, Empatica E4 wrist-worn PPG).

The system detects stress from wearable signals and autonomously generates a
clinical summary report when a personalised threshold is crossed.

## Key Finding: Data Leakage in Reported Accuracy

The base paper reports 97% Random Forest accuracy. Our reproduction shows
this figure is explained by **time-based data leakage**: stress tasks occur
at fixed times in the protocol, so including the `Time(sec)` column as a
feature lets the model memorise the schedule instead of learning physiology.

| Setup | Accuracy |
|---|---|
| Random Forest with Time feature (leakage) | **97.77%** |
| Random Forest without Time feature (leakage-free) | **74.27%** |

All results in this project therefore use leakage-free, participant-wise
evaluation, where test participants are unseen during training.

## Multi-Agent Architecture

| Agent | Role |
|---|---|
| **Model Agent** | Runs the trained ML model and returns stress probability |
| **Clinical Summary Agent** | Generates a structured report with recommendation when triggered |
| **Supervisor Agent** | Coordinates agents, checks the dynamic personalised threshold, keeps an audit trace |
| **Memory Agent** | Remembers each person's baseline HR across sessions and updates it over time |

## Contributions

1. **Leakage analysis** — demonstrated that the reported 97% accuracy is
   reproduced only when the Time column leaks the task schedule.
2. **Leakage-free participant-wise evaluation** — Group K-Fold cross
   validation with unseen participants in every test fold.
3. **Personalised physiological features** — HR delta and HR ratio relative
   to each person's own baseline; these were the most important features.
4. **Dynamic personalised threshold** — if HR rises 15 bpm or more above the
   personal baseline, the Supervisor triggers the Clinical Summary Agent
   even when the model is uncertain.
5. **Memory-based baseline adaptation** — the Memory Agent updates each
   person's baseline across sessions.
6. **Transparent audit trace** — every agent decision is recorded, so the
   system can explain why a report was generated.

## Dataset

- Stress-Predict dataset: https://github.com/italha-d/Stress-Predict-Dataset
- Processed file used: `Improved_All_Combined_hr_rsp_binary.csv`
- 112,516 rows, 34 participants in the processed file
- Columns: Participant, HR, respr, Time(sec), Label (0 = no stress, 1 = stress)
- 44 missing HR values removed during preprocessing

## Methodology

1. Dataset exploration (EDA)
2. Preprocessing: missing-value removal
3. Feature engineering: HR delta from personal baseline, HR ratio, rolling means
4. 60-second window features: HR mean/std/max/min, RR mean/std, delta and ratio means
5. Participant-wise Group K-Fold cross validation (5 folds)
6. Model comparison: Random Forest, AdaBoost, HistGradientBoosting,
   XGBoost, LightGBM, Voting Ensemble
7. Hyperparameter tuning with RandomizedSearchCV
8. Per-participant personalised model evaluation
9. Data leakage analysis with the Time feature
10. Multi-agent workflow with dynamic threshold and memory
11. PDF clinical report generation (ReportLab)
12. Gradio dashboard for live demonstration

## Results (Group K-Fold, unseen participants)

| Model / Setup | Accuracy | F1 | AUC-ROC |
|---|---|---|---|
| Random Forest | 0.6723 | 0.2906 | 0.5978 |
| AdaBoost | 0.6586 | 0.0718 | 0.6108 |
| HistGradientBoosting | 0.6263 | 0.3034 | 0.5865 |
| Proposed Voting Ensemble | 0.6586 | 0.2806 | 0.6070 |
| XGBoost | 0.6284 | 0.3436 | 0.5745 |
| LightGBM | 0.6163 | 0.4030 | 0.5779 |
| Per-Participant Personalised RF (average) | 0.7116 | — | — |
| RF with Time feature (leakage) | 0.9777 | — | — |
| RF without Time feature (leakage-free) | 0.7427 | — | — |

Hyperparameter tuning improved Random Forest F1 from 0.2906 to 0.4289
(best parameters: n_estimators=200, max_depth=10, min_samples_split=5,
min_samples_leaf=1).

## Notebook

- `01_dataset_exploration.ipynb` — complete step-by-step workflow with
  headings: dataset loading, EDA, preprocessing, feature engineering, model
  training, K-fold evaluation, hyperparameter tuning, leakage analysis,
  multi-agent system, PDF report, diagrams and Gradio dashboard.

## Tech Stack

Python, pandas, NumPy, scikit-learn, XGBoost, LightGBM, Matplotlib,
ReportLab, Gradio, Google Colab

## Base Paper

Iqbal, T., Curry, E. & Ullah, I. (2026). Agentic AI System for Stress
Monitoring: A Multi-agent Healthcare Crew. *International Journal of
Computational Intelligence Systems*, 19:95.
DOI: 10.1007/s44196-026-01215-0

## Disclaimer

This is a research prototype for academic purposes. It is not a medical
device and must not be used for clinical diagnosis.
