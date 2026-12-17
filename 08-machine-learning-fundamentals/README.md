# 08 · Machine Learning Fundamentals

Supervised, unsupervised and reinforcement learning with scikit-learn and NumPy, applied to classic datasets.

| Notebook | Technique | Result |
|---|---|---|
| [`naive_bayes_spam_classifier.ipynb`](naive_bayes_spam_classifier.ipynb) | Label encoding + Gaussian Naïve Bayes (toy weather dataset) | Interpretable "play outside?" predictions |
| | Naïve Bayes, multiclass (UCI Wine, 70/30 split) | **90.7% accuracy** |
| | Bag-of-words (`CountVectorizer`) + Multinomial Naïve Bayes on 5,572 SMS messages (13% spam) | **98.9% accuracy** on 1,393 held-out messages |
| [`kmeans_and_q_learning.ipynb`](kmeans_and_q_learning.ipynb) | K-Means on Titanic passengers (imputation, encoding, feature selection, silhouette analysis) | 63% → **67%** agreement with survival after tuning (silhouette 0.31) |
| | Q-Learning with the Bellman equation (γ = 0.75, α = 0.9) to navigate a 15-room building | Optimal routes, e.g. L1 → L2 → L7 → L12 → L13 → L14 → L15 |

## What it shows

- End-to-end ML workflow: exploratory analysis, missing-value imputation, categorical encoding, train/test split and evaluation.
- Picking the model for the data: Multinomial NB for word counts vs. Gaussian NB for continuous features.
- Knowing when a method is the wrong tool: unsupervised K-Means used as a survival classifier tops out around 67%, a useful baseline before moving to supervised models.
- Reinforcement learning from scratch: a reward matrix from the building layout, temporal-difference updates of the Q-matrix, and greedy policy extraction.

## Stack

Python · scikit-learn · pandas · NumPy · Matplotlib

## Run it

```bash
pip install -r requirements.txt
jupyter notebook
```

## Data

- SMS Spam Collection: Almeida & Hidalgo, [UCI Machine Learning Repository](https://archive.ics.uci.edu/dataset/228/sms+spam+collection).
- Titanic: [Kaggle "Titanic: Machine Learning from Disaster"](https://www.kaggle.com/c/titanic).
- Wine: scikit-learn built-in dataset.

Built during the MIT xPRO Data Engineering program (Modules 20–21: machine learning).
