# Agentic Stress Monitoring System

Multi-agent Agentic AI system for personalised stress monitoring from wearable heart-rate (HR) and respiratory-rate (RR) signals.

**BS AI Final Year Project — Bacha Khan University Charsadda**

## Overview

This project reproduces and extends the research workflow of the base paper
*"Agentic AI System for Stress Monitoring: A Multi-agent Healthcare Crew"*
(Iqbal, Curry & Ullah, University of Galway, 2026) using the open
**Stress-Predict dataset** (35 participants, Empatica E4 wrist-worn PPG).

The system detects stress from wearable signals and autonomously generates a
clinical summary report when a personalised threshold is crossed.

## Multi-Agent Architecture

| Agent | Role |
|---|---|
| **Model Agent** | Runs the trained ML model and returns stress probability |
| **Clinical Summary Agent** | Generates a structured report with recommendation when triggered |
| **Supervisor Agent** | Coordinates agents, checks the dynamic personalised threshold, keeps an audit trace |

## Contribution

- **Dynamic personalised thresholding:** each person's current HR is compared
  with their own baseline HR. If HR rises 15 bpm or more above baseline, the
  Supervisor triggers the Clinical Summary Agent even if the model is uncertain.
- **Transparent audit trace:** every agent decision is recorded, so the system
  can explain *why* a report was generated.
- **Honest participant-wise evaluation:** train and test sets contain different
  participants, so the model is tested on unseen people.

## Dataset

- Stress-Predict dataset: https://github.com/italha-d/Stress-Predict-Dataset
- Processed file used: `Improved_All_Combined_hr_rsp_binary.csv`
- 112,516 rows, 34 participants in the processed file
- Columns: Participant, HR, respr, Time(sec), Label (0 = no stress, 1 = stress)
- 44 missing HR values removed during preprocessing

## Methodology

1. Dataset exploration (EDA)
2. Preprocessing: missing-value removal
3. Feature engineering: HR delta from personal baseline, HR ratio, 30-second rolling means
4. 60-second window features: HR mean/std/max/min, RR mean/std, delta and ratio means
5. Participant-wise train/test split (70/30, GroupShuffleSplit)
6. Model comparison: Random Forest, AdaBoost, HistGradientBoosting
7. Multi-agent workflow with dynamic personalised threshold
8. PDF clinical report generation (ReportLab)
9. Gradio dashboard for live demonstration

## Results (participant-wise test, unseen participants)

| Model | Accuracy |
|---|---|
| Random Forest | 64.7% |
| AdaBoost | 68.1% |
| HistGradientBoosting | 62.4% |

Note: the base paper reports higher accuracy with a different evaluation
setup. This project deliberately uses participant-wise splitting, which is a
harder and more honest test of generalisation to new people.

## Notebook

- `01_dataset_exploration.ipynb` — complete step-by-step workflow:
  dataset loading, EDA, preprocessing, feature engineering, model training,
  multi-agent system, PDF report and Gradio dashboard.

## Tech Stack

Python, pandas, NumPy, scikit-learn, Matplotlib, ReportLab, Gradio, Google Colab

## Base Paper

Iqbal, T., Curry, E. & Ullah, I. (2026). Agentic AI System for Stress
Monitoring: A Multi-agent Healthcare Crew. *International Journal of
Computational Intelligence Systems*, 19:95.
DOI: 10.1007/s44196-026-01215-0

## Disclaimer

This is a research prototype for academic purposes. It is not a medical
device and must not be used for clinical diagnosis.
