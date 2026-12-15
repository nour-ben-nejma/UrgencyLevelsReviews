# UrgencyLevelsReviews
# Restaurant Review Urgency Detection

A machine learning project that classifies restaurant reviews by urgency level, so that the most serious complaints (food poisoning, foreign objects, threats) can be handled first.

The reviews come from Tunisian restaurants and are written in Arabic, Tunisian darija (often in Latin letters), French and English.

## Urgency levels

| Level | Meaning | Example |
|---|---|---|
| `critique` | Real danger or explicit threat | "My son had food poisoning after the meal" |
| `élevée` | Strong anger, no danger | "Terrible service, I will never come back" |
| `faible` | Mild complaint or remark | "The pizza was cold" |
| `aucune` | Positive or neutral review | "Excellent meal, thank you!" |

## Method

1. **Data collection**: Google Maps reviews from 15 restaurants in 5 cities (Tunis, Sfax, Sousse, Bizerte, Gabès), scraped with Apify.
2. **Cleaning**: keep Tunisian reviews only, remove empty texts, duplicates and very short reviews, normalise Arabic text. 8,337 raw reviews became 3,258.
3. **Annotation**: a random sample of reviews labelled by hand with the four-level guide.
4. **Split**: train/test split grouped by restaurant, so the model cannot recognise a restaurant instead of reading the review.
5. **Model selection**: six combinations of vectorisation (word or character TF-IDF) and classifier (linear SVM, logistic regression, Naive Bayes), compared with grouped cross-validation on the training set only.
6. **Final model**: character TF-IDF (2–5 grams) + linear SVM.


## Installation

```bash
git clone https://github.com/<your-username>/restaurant-review-urgency-detection.git
cd restaurant-review-urgency-detection
pip install -r requirements.txt
```

## Usage

**Demo interface:**

```bash
streamlit run app.py
```

Then open http://localhost:8501, write a review, and click **Analyser et enregistrer**. Each analysed review is saved locally in `avis_enregistres.csv` with its level, coloured by urgency.


## Reproducing the results

1. Run `01_preparation.ipynb` to clean the raw data and create the annotation files.
2. Annotate the files using the urgency guide above.
3. Run `02_modele.ipynb` from top to bottom.

## Data and ethics

The review data is not included in this repository. It comes from public Google Maps reviews, and it contains personal names and opinions. Use it only for this academic project, and do not redistribute it.
