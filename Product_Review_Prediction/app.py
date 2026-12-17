"""ReviewIQ - AI-Powered Product Review Rating Prediction System."""

from datetime import datetime
import html
import time

import pandas as pd
import streamlit as st

from utils.charts import (
    create_dataset_category_chart,
    create_probability_bar,
    create_rating_distribution_chart,
    create_sentiment_bar,
    create_sentiment_donut,
)
from utils.data_loader import filter_dataset, get_dataset_summary, load_dataset
from utils.ml_engine import (
    CATEGORY_META,
    load_ml_artifacts,
    predict_review,
)
from utils.preprocessing import validate_review_input
from utils.styles import (
    clean_html,
    get_custom_css,
    get_feature_icons,
    get_hero_illustration_svg,
    get_logo_svg,
    render_feature_card,
    render_kpi_card,
    render_page_header,
    render_token_chips,
)

PAGES = [
    "Home",
    "Review Analyzer",
    "Analytics Dashboard",
    "Dataset Explorer",
]

SAMPLE_REVIEWS = [
    {
        "label": "Positive Example",
        "text": "Excellent product and amazing quality! Fast delivery and great packaging, highly recommended.",
    },
    {
        "label": "Neutral Example",
        "text": "It works as expected. Quality is okay for the price, decent product for daily use.",
    },
    {
        "label": "Negative Example",
        "text": "Very poor quality. Damaged item received and stopped working after two days. Waste of money.",
    },
    {
        "label": "Short Praise",
        "text": "Superb performance and design, very happy with this purchase.",
    },
]

st.set_page_config(
    page_title="ReviewIQ | Product Review Analytics",
    page_icon=None,
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(get_custom_css(), unsafe_allow_html=True)


@st.cache_resource(show_spinner=False)
def _cached_ml_artifacts():
    return load_ml_artifacts()


@st.cache_data(show_spinner=False)
def _cached_dataset():
    return load_dataset()


def _init_session_state() -> None:
    if "nav_page" not in st.session_state:
        st.session_state["nav_page"] = "Home"
    if "history" not in st.session_state:
        st.session_state["history"] = []
    if "review_input" not in st.session_state:
        st.session_state["review_input"] = ""
    if "last_prediction" not in st.session_state:
        st.session_state["last_prediction"] = None


def _navigate_to(page_name: str) -> None:
    if page_name in PAGES:
        st.session_state["nav_page"] = page_name


def _set_review_input(text: str) -> None:
    st.session_state["review_input"] = text


def _clear_review_input() -> None:
    st.session_state["review_input"] = ""
    st.session_state["last_prediction"] = None


def _clear_history() -> None:
    st.session_state["history"] = []


def _record_prediction(result) -> None:
    st.session_state["history"].insert(
        0,
        {
            "Timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "Review": result.raw_review,
            "Cleaned Text": result.cleaned_review,
            "Sentiment": result.sentiment_label,
            "Category": result.category,
            "Model Probability": round(result.top_probability * 100, 1),
        },
    )


def _run_sample_batch(model, vectorizer) -> None:
    for sample in SAMPLE_REVIEWS[:3]:
        res = predict_review(sample["text"], model, vectorizer)
        _record_prediction(res)


_init_session_state()
model, vectorizer, model_error = _cached_ml_artifacts()
dataset_df, dataset_error = _cached_dataset()


# ---------------- SIDEBAR ----------------
with st.sidebar:
    st.markdown(
        clean_html(f"""
        <div style="display:flex;align-items:center;gap:12px;padding:0.4rem 0 0.9rem 0;">
            {get_logo_svg(40)}
            <div>
                <div style="font-family:'IBM Plex Sans',sans-serif;font-size:1.22rem;font-weight:700;color:#F2F4F5;line-height:1.1;">ReviewIQ</div>
                <div style="font-size:0.78rem;color:#9AA3AD;font-weight:500;">Review Classification Suite</div>
            </div>
        </div>
        """),
        unsafe_allow_html=True,
    )

    selected_page = st.radio(
        "Navigation",
        PAGES,
        key="nav_page",
    )

    st.markdown("<div style='height:0.6rem;'></div>", unsafe_allow_html=True)

    status_bg = "#14532D" if not model_error else "#7F1D1D"
    status_fg = "#A7F3D0" if not model_error else "#FECACA"
    status_label = "Model Ready" if not model_error else "Model Load Issue"
    vocab_note = (
        f"TF-IDF ({len(getattr(vectorizer, 'vocabulary_', {}))} tokens) • MultinomialNB"
        if not model_error
        else "Check model files"
    )

    st.markdown(
        clean_html(f"""
        <div style="background:#131619;border:1px solid #252B31;border-radius:12px;padding:0.9rem 1rem;margin-top:0.5rem;">
            <div style="display:inline-block;background:{status_bg};color:{status_fg};font-size:0.72rem;font-weight:700;padding:0.2rem 0.6rem;border-radius:6px;margin-bottom:0.45rem;">
                {status_label}
            </div>
            <div style="font-size:0.8rem;color:#E8ECEF;font-weight:600;">{vocab_note}</div>
            <div style="font-size:0.76rem;color:#9AA3AD;margin-top:0.35rem;">
                Session Reviews: <b style="color:#F2F4F5;">{len(st.session_state["history"])}</b>
            </div>
        </div>
        """),
        unsafe_allow_html=True,
    )

    st.markdown(
        clean_html("""
        <div style="font-size:0.74rem;color:#6E7781;margin-top:1.4rem;text-align:center;">
            ReviewIQ • Sentiment &amp; Rating Classifier
        </div>
        """),
        unsafe_allow_html=True,
    )


# ---------------- PAGE: HOME ----------------
if selected_page == "Home":
    hero_left, hero_right = st.columns([1.25, 1.0], gap="large")

    with hero_left:
        st.markdown(
            clean_html(f"""
            <div class="hero-shell">
                <div style="display:flex;align-items:center;gap:10px;margin-bottom:1.1rem;">
                    {get_logo_svg(32)}
                    <span style="font-family:'IBM Plex Sans',sans-serif;font-weight:700;font-size:1.05rem;color:#F2F4F5;">ReviewIQ</span>
                    <span class="hero-pill" style="margin-bottom:0;margin-left:auto;">TF-IDF + Multinomial Naive Bayes</span>
                </div>
                <h1 class="hero-title">Understand Every Product Review.</h1>
                <p class="hero-subtitle">
                    Turn unstructured customer feedback into clear rating tiers.
                    ReviewIQ runs text normalization, TF-IDF vectorization, and Multinomial Naive Bayes
                    classification to sort reviews into Positive, Neutral, and Negative categories.
                </p>
            </div>
            """),
            unsafe_allow_html=True,
        )

        cta_col1, cta_col2, _ = st.columns([1.15, 1.15, 1.2])
        with cta_col1:
            st.button(
                "Get Started",
                type="primary",
                width="stretch",
                on_click=_navigate_to,
                args=("Review Analyzer",),
            )
        with cta_col2:
            st.button(
                "Explore Dataset",
                width="stretch",
                on_click=_navigate_to,
                args=("Dataset Explorer",),
            )

    with hero_right:
        st.markdown(
            clean_html(f"""
            <div class="glass-card" style="padding:1rem;">
                {get_hero_illustration_svg()}
            </div>
            """),
            unsafe_allow_html=True,
        )

    st.markdown("<div style='height:0.6rem;'></div>", unsafe_allow_html=True)

    # Three Core Feature Cards
    icons = get_feature_icons()
    f1, f2, f3 = st.columns(3, gap="medium")

    with f1:
        st.markdown(
            render_feature_card(
                icon_svg=icons["ai"],
                bg_color="#12241A",
                title="Automated Rating Prediction",
                description=(
                    "Processes customer text through lowercase normalization, noise removal, "
                    "TF-IDF feature extraction, and trained Naive Bayes classification."
                ),
            ),
            unsafe_allow_html=True,
        )
    with f2:
        st.markdown(
            render_feature_card(
                icon_svg=icons["sentiment"],
                bg_color="#261316",
                title="Sentiment Breakdown",
                description=(
                    "Maps ratings cleanly into HIGH (Positive), MEDIUM (Neutral), and LOW (Negative) "
                    "tiers while showing model class probabilities and matched vocabulary tokens."
                ),
            ),
            unsafe_allow_html=True,
        )
    with f3:
        st.markdown(
            render_feature_card(
                icon_svg=icons["analytics"],
                bg_color="#1A1E22",
                title="Session & Dataset Analytics",
                description=(
                    "Tracks live session predictions with interactive Plotly visualizations, "
                    "dataset filtering, and one-click CSV report exports."
                ),
            ),
            unsafe_allow_html=True,
        )

    st.markdown("<div style='height:1.1rem;'></div>", unsafe_allow_html=True)

    # Live System Snapshot
    total_rows = f"{len(dataset_df):,}" if dataset_df is not None else "Unavailable"
    vocab_count = str(len(getattr(vectorizer, "vocabulary_", {}))) if vectorizer is not None else "N/A"
    m1, m2, m3, m4 = st.columns(4, gap="medium")
    with m1:
        st.markdown(render_kpi_card("ML Classifier", "Multinomial NB", "Saved scikit-learn model"), unsafe_allow_html=True)
    with m2:
        st.markdown(render_kpi_card("Feature Extraction", "TF-IDF", f"{vocab_count} vocabulary terms"), unsafe_allow_html=True)
    with m3:
        st.markdown(render_kpi_card("Training Corpus", total_rows, "Labeled product reviews"), unsafe_allow_html=True)
    with m4:
        st.markdown(render_kpi_card("Prediction Classes", "3 Tiers", "HIGH / MEDIUM / LOW"), unsafe_allow_html=True)


# ---------------- PAGE: REVIEW ANALYZER ----------------
elif selected_page == "Review Analyzer":
    st.markdown(
        render_page_header(
            kicker="Classification Workspace",
            title="Review Analyzer",
            description=(
                "Enter any product review below to classify sentiment using the saved TF-IDF vectorizer "
                "and Multinomial Naive Bayes model."
            ),
        ),
        unsafe_allow_html=True,
    )

    if model_error:
        st.error(model_error)
        st.stop()

    left_col, right_col = st.columns([1.35, 1.0], gap="large")

    with left_col:
        st.markdown("#### Enter Customer Review")
        st.text_area(
            "Product review text",
            key="review_input",
            height=175,
            placeholder="Example: Amazing quality and fast delivery. Worth every penny!",
            label_visibility="collapsed",
        )

        st.markdown("**Try an example review:**")
        ex_cols = st.columns(4, gap="small")
        for idx, sample in enumerate(SAMPLE_REVIEWS):
            with ex_cols[idx]:
                st.button(
                    sample["label"],
                    key=f"sample_btn_{idx}",
                    width="stretch",
                    on_click=_set_review_input,
                    args=(sample["text"],),
                )

        st.markdown("<div style='height:0.4rem;'></div>", unsafe_allow_html=True)
        act_col1, act_col2 = st.columns([2.2, 1.0], gap="small")
        with act_col1:
            analyze_clicked = st.button(
                "Analyze Review",
                type="primary",
                width="stretch",
            )
        with act_col2:
            st.button(
                "Clear",
                width="stretch",
                on_click=_clear_review_input,
            )

        if analyze_clicked:
            raw_text = st.session_state.get("review_input", "")
            is_valid, _, validation_msg = validate_review_input(raw_text)
            if not is_valid:
                st.warning(validation_msg)
            else:
                try:
                    with st.spinner("Preprocessing review and running Naive Bayes inference..."):
                        time.sleep(0.25)
                        result = predict_review(raw_text, model, vectorizer)
                    st.session_state["last_prediction"] = result
                    _record_prediction(result)
                except Exception as exc:
                    st.error(f"An unexpected error occurred during prediction: {exc}")

    with right_col:
        st.markdown("#### Prediction Output")
        last_result = st.session_state.get("last_prediction")

        if last_result is None:
            st.markdown(
                clean_html("""
                <div class="glass-card" style="text-align:center;padding:2.3rem 1.5rem;">
                    <div style="font-family:'IBM Plex Sans',sans-serif;font-size:1.12rem;font-weight:700;color:#F2F4F5;margin-bottom:0.45rem;">
                        Ready to Analyze
                    </div>
                    <p style="font-size:0.9rem;color:#9AA3AD;margin:0;">
                        Type a review or pick one of the example prompts on the left, then click
                        <b style="color:#E8ECEF;">Analyze Review</b> to view the real model prediction and probability breakdown.
                    </p>
                </div>
                """),
                unsafe_allow_html=True,
            )
        else:
            meta = CATEGORY_META.get(last_result.category, CATEGORY_META["MEDIUM"])
            prob_pct = f"{last_result.top_probability * 100:.1f}%"

            st.markdown(
                clean_html(f"""
                <div class="result-card" style="background:{meta['card_bg']};border:1.5px solid {meta['border']};margin-top:0;">
                    <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:8px;margin-bottom:0.8rem;">
                        <span class="result-badge" style="background:{meta['badge_bg']};color:{meta['badge_text']};">
                            Category: {html.escape(last_result.category)}
                        </span>
                        <span style="font-size:0.82rem;font-weight:600;color:#CBD5E1;">
                            Model Probability: {prob_pct}
                        </span>
                    </div>
                    <div style="font-family:'IBM Plex Sans',sans-serif;font-size:1.75rem;font-weight:700;color:#F2F4F5;line-height:1.15;margin-bottom:0.35rem;">
                        {html.escape(last_result.sentiment_label)}
                    </div>
                    <div style="font-size:0.92rem;font-weight:600;color:{meta['accent']};margin-bottom:0.55rem;">
                        {html.escape(meta['headline'])}
                    </div>
                    <p style="font-size:0.88rem;color:#C2C8D0;line-height:1.55;margin:0;">
                        {html.escape(meta['description'])}
                    </p>
                </div>
                """),
                unsafe_allow_html=True,
            )

            st.plotly_chart(
                create_probability_bar(last_result.probabilities),
                use_container_width=True,
                config={"displayModeBar": False},
            )

            st.caption(
                "Note: Model probability reflects Multinomial Naive Bayes posterior probability "
                "over the synthetic training vocabulary, not guaranteed real-world certainty."
            )

            with st.expander("Pipeline Transparency (Preprocessed Text & Matched Tokens)", expanded=False):
                st.markdown(f"**Cleaned Text:** `{last_result.cleaned_review}`")
                st.markdown(
                    f"**Vocabulary Matches:** {len(last_result.matched_tokens)} of "
                    f"{last_result.total_tokens} input tokens recognized by TF-IDF"
                )
                st.markdown(render_token_chips(last_result.matched_tokens), unsafe_allow_html=True)

    # Recent session predictions right on Analyzer for multi-review convenience
    if st.session_state["history"]:
        st.markdown("<div style='height:0.8rem;'></div>", unsafe_allow_html=True)
        st.markdown("#### Recent Predictions in This Session")
        recent_df = pd.DataFrame(st.session_state["history"][:5])
        st.dataframe(recent_df, width="stretch", hide_index=True)


# ---------------- PAGE: ANALYTICS DASHBOARD ----------------
elif selected_page == "Analytics Dashboard":
    st.markdown(
        render_page_header(
            kicker="Live Session Telemetry",
            title="Analytics Dashboard",
            description=(
                "Monitor real predictions made during this session, inspect sentiment distribution, "
                "and export your analysis history as CSV."
            ),
        ),
        unsafe_allow_html=True,
    )

    history_list = st.session_state.get("history", [])

    if not history_list:
        st.markdown(
            clean_html("""
            <div class="glass-card" style="text-align:center;padding:2.4rem 1.8rem;">
                <h3 style="margin-top:0;margin-bottom:0.5rem;">No Reviews Analyzed in This Session Yet</h3>
                <p style="color:#9AA3AD;max-width:560px;margin:0 auto 1.2rem auto;">
                    All charts and metrics on this dashboard are computed strictly from real model predictions
                    run in your current session. Analyze a review or run the model on 3 sample reviews below.
                </p>
            </div>
            """),
            unsafe_allow_html=True,
        )
        st.markdown("<div style='height:0.6rem;'></div>", unsafe_allow_html=True)
        empty_c1, empty_c2, _ = st.columns([1.2, 1.4, 1.4])
        with empty_c1:
            st.button(
                "Go to Review Analyzer",
                type="primary",
                width="stretch",
                on_click=_navigate_to,
                args=("Review Analyzer",),
            )
        with empty_c2:
            if not model_error:
                st.button(
                    "Analyze 3 Sample Reviews Now",
                    width="stretch",
                    on_click=_run_sample_batch,
                    args=(model, vectorizer),
                )
    else:
        history_df = pd.DataFrame(history_list)
        total_reviews = len(history_df)
        pos_count = int((history_df["Category"] == "HIGH").sum())
        neu_count = int((history_df["Category"] == "MEDIUM").sum())
        neg_count = int((history_df["Category"] == "LOW").sum())

        k1, k2, k3, k4 = st.columns(4, gap="medium")
        with k1:
            st.markdown(render_kpi_card("Total Reviews", str(total_reviews), "Processed this session"), unsafe_allow_html=True)
        with k2:
            pct_pos = f"{(pos_count / total_reviews) * 100:.0f}% of total"
            st.markdown(render_kpi_card("Positive (HIGH)", str(pos_count), pct_pos), unsafe_allow_html=True)
        with k3:
            pct_neu = f"{(neu_count / total_reviews) * 100:.0f}% of total"
            st.markdown(render_kpi_card("Neutral (MEDIUM)", str(neu_count), pct_neu), unsafe_allow_html=True)
        with k4:
            pct_neg = f"{(neg_count / total_reviews) * 100:.0f}% of total"
            st.markdown(render_kpi_card("Negative (LOW)", str(neg_count), pct_neg), unsafe_allow_html=True)

        st.markdown("<div style='height:0.9rem;'></div>", unsafe_allow_html=True)

        counts = {"Positive": pos_count, "Neutral": neu_count, "Negative": neg_count}
        chart_c1, chart_c2 = st.columns(2, gap="medium")
        with chart_c1:
            st.plotly_chart(
                create_sentiment_donut(counts, title="Category Distribution (Share)"),
                use_container_width=True,
                config={"displayModeBar": False},
            )
        with chart_c2:
            st.plotly_chart(
                create_sentiment_bar(counts, title="Sentiment Volume Comparison"),
                use_container_width=True,
                config={"displayModeBar": False},
            )

        st.markdown("<div style='height:1rem;'></div>", unsafe_allow_html=True)
        st.markdown("#### Recent Prediction History")
        st.dataframe(history_df, width="stretch", hide_index=True)

        dl_col, clr_col, _ = st.columns([1.2, 1.0, 2.0], gap="small")
        with dl_col:
            csv_bytes = history_df.to_csv(index=False).encode("utf-8")
            st.download_button(
                label="Download Predictions CSV",
                data=csv_bytes,
                file_name="reviewiq_predictions.csv",
                mime="text/csv",
                width="stretch",
            )
        with clr_col:
            st.button(
                "Clear History",
                width="stretch",
                on_click=_clear_history,
            )


# ---------------- PAGE: DATASET EXPLORER ----------------
elif selected_page == "Dataset Explorer":
    st.markdown(
        render_page_header(
            kicker="Training & Evaluation Corpus",
            title="Dataset Explorer",
            description=(
                "Inspect product_reviews.csv, explore rating and category distributions, "
                "and search or filter records interactively."
            ),
        ),
        unsafe_allow_html=True,
    )

    if dataset_error:
        st.error(dataset_error)
        st.stop()

    summary = get_dataset_summary(dataset_df)

    d1, d2, d3, d4 = st.columns(4, gap="medium")
    with d1:
        st.markdown(render_kpi_card("Total Records", f"{summary['total_records']:,}", "Rows in CSV"), unsafe_allow_html=True)
    with d2:
        st.markdown(render_kpi_card("Dataset Columns", str(summary["num_columns"]), ", ".join(dataset_df.columns[:4])), unsafe_allow_html=True)
    with d3:
        st.markdown(render_kpi_card("Unique Templates", str(summary["unique_reviews"]), "Distinct review texts"), unsafe_allow_html=True)
    with d4:
        st.markdown(render_kpi_card("Missing Values", str(summary["missing_values"]), "Null cells detected"), unsafe_allow_html=True)

    st.markdown("<div style='height:0.9rem;'></div>", unsafe_allow_html=True)

    # Charts
    dc1, dc2 = st.columns(2, gap="medium")
    with dc1:
        st.plotly_chart(
            create_rating_distribution_chart(dataset_df),
            use_container_width=True,
            config={"displayModeBar": False},
        )
    with dc2:
        st.plotly_chart(
            create_dataset_category_chart(dataset_df),
            use_container_width=True,
            config={"displayModeBar": False},
        )

    st.markdown("<div style='height:1rem;'></div>", unsafe_allow_html=True)
    st.markdown("#### Search & Filter Reviews")

    f_col1, f_col2, f_col3 = st.columns([1.6, 1.1, 1.1], gap="medium")
    with f_col1:
        search_query = st.text_input(
            "Search review text",
            placeholder="Search keywords (e.g., quality, delivery, expected)...",
        )
    with f_col2:
        all_categories = sorted(dataset_df["category"].astype(str).unique().tolist())
        selected_categories = st.multiselect(
            "Filter by Category",
            options=all_categories,
            default=all_categories,
        )
    with f_col3:
        all_ratings = sorted(dataset_df["rating"].unique().tolist())
        selected_ratings = st.multiselect(
            "Filter by Rating",
            options=all_ratings,
            default=all_ratings,
        )

    filtered_df = filter_dataset(
        dataset_df,
        search_query=search_query,
        selected_categories=selected_categories,
        selected_ratings=selected_ratings,
    )

    st.caption(f"Showing **{len(filtered_df):,}** of **{len(dataset_df):,}** records.")
    st.dataframe(filtered_df, width="stretch", hide_index=True)

    st.download_button(
        label="Download Filtered Dataset CSV",
        data=filtered_df.to_csv(index=False).encode("utf-8"),
        file_name="filtered_product_reviews.csv",
        mime="text/csv",
    )
