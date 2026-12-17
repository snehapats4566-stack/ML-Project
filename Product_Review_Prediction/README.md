# ReviewIQ — AI-Powered Product Review Rating Prediction System

ReviewIQ is a pastel SaaS-styled Machine Learning web application built with **Python**, **Streamlit**, **Scikit-learn**, and **Plotly**. It classifies product reviews into **Positive (`HIGH`)**, **Neutral (`MEDIUM`)**, and **Negative (`LOW`)** sentiment tiers using a trained **Multinomial Naive Bayes** model and **TF-IDF Vectorizer**.

---

## Project Structure

```
Product_Review_Prediction/
├── app.py                      # Main multi-page Streamlit application
├── requirements.txt            # Python dependencies (pinned for scikit-learn 1.6.1 compatibility)
├── README.md                   # Project overview & macOS / Cloud run instructions
├── review_model.pkl            # Saved Multinomial Naive Bayes classifier
├── tfidf_vectorizer.pkl        # Saved TF-IDF vectorizer (62-term vocabulary)
├── .streamlit/
│   └── config.toml             # Explicit pastel light theme & Streamlit config
├── data/
│   └── product_reviews.csv     # 1,000 labeled product reviews (review, rating, category, cleaned_review)
└── utils/
    ├── __init__.py
    ├── preprocessing.py        # Text cleaning & input validation
    ├── ml_engine.py            # Model loading, real prediction pipeline, and evaluation metrics
    ├── data_loader.py          # Dataset loading, summary stats, and search/filtering
    ├── styles.py               # Pastel glassmorphism CSS, SVG logo, and hero illustration
    └── charts.py               # Interactive Plotly charts in pastel theme
```

---

## Features

- **Home:** Branded ReviewIQ hero section, custom pastel vector illustration, quick-start CTA, feature highlights, and live model/dataset metrics.
- **Review Analyzer:** Interactive text box, one-click sample review prompts, input validation, loading indicator, real-time ML inference (`HIGH` = Positive, `MEDIUM` = Neutral, `LOW` = Negative), Multinomial NB class probability chart, and matched TF-IDF token transparency.
- **Analytics Dashboard:** Live session telemetry (total, positive, neutral, negative counts), interactive Plotly donut and bar charts, recent prediction history table, and CSV export.
- **Dataset Explorer:** Explore `data/product_reviews.csv` (1,000 records), filter by keyword/category/rating, inspect star & category distributions, and download filtered CSV data.
- **About Project:** Full explanation of problem statement, ML workflow, TF-IDF vectorization, Multinomial Naive Bayes, holdout confusion matrix & classification report, and synthetic data limitations.

---

## Running on macOS

1. Open **Terminal** and navigate to the project directory:
   ```zsh
   cd /Users/apple/Desktop/Product_Review_Prediction
   ```

2. *(Optional if packages are not installed)* Install dependencies:
   ```zsh
   python3 -m pip install -r requirements.txt
   ```

3. Launch the Streamlit application:
   ```zsh
   python3 -m streamlit run app.py
   ```
   *(If `streamlit` is in your PATH, `streamlit run app.py` also works.)*

4. Open the URL shown in Terminal (typically `http://localhost:8501`).

> **Tip if you ever saw a blank screen previously:** Make sure you launch from inside `/Users/apple/Desktop/Product_Review_Prediction`, clear any stale browser tab cache (`Cmd + Shift + R`), and verify no old background Streamlit process is holding port `8501` (or pass `--server.port 8502`).

---

## Deploying to Streamlit Community Cloud

1. Push this repository (including `app.py`, `requirements.txt`, `.streamlit/config.toml`, `review_model.pkl`, `tfidf_vectorizer.pkl`, `data/product_reviews.csv`, and `utils/`) to GitHub.
2. On [Streamlit Community Cloud](https://share.streamlit.io/), click **New app**, select your repository/branch, and set **Main file path** to `app.py`.
3. Click **Deploy**. Pinning `scikit-learn==1.6.1` in `requirements.txt` ensures clean deserialization of the saved `.pkl` files.

---

## Limitations of Synthetic Data

`data/product_reviews.csv` contains 1,000 synthetic rows built from 23 distinct review templates. While the saved Multinomial Naive Bayes model achieves 100% accuracy on a stratified 80:20 split of this synthetic dataset, real-world customer reviews contain wider vocabulary, slang, sarcasm, and domain-specific nuances. Additional validation and retraining on real customer review datasets is recommended before production deployment.
