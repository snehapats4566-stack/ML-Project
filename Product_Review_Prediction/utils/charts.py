"""Interactive Plotly chart builders styled in ReviewIQ's black, red, and dark green theme."""

from typing import Dict

import pandas as pd
import plotly.graph_objects as go

SENTIMENT_COLORS = {
    "Positive": "#1F7A4C",
    "Neutral": "#64748B",
    "Negative": "#B91C1C",
    "HIGH": "#1F7A4C",
    "MEDIUM": "#64748B",
    "LOW": "#B91C1C",
}

TEXT_COLOR = "#E8ECEF"
MUTED_COLOR = "#9AA3AD"
GRID_COLOR = "rgba(255, 255, 255, 0.08)"


def _apply_dark_layout(fig: go.Figure, title: str = "", height: int = 340) -> go.Figure:
    """Apply consistent dark charcoal styling and readable typography to Plotly figures."""
    fig.update_layout(
        title=dict(text=title, font=dict(size=15, color=TEXT_COLOR, family="IBM Plex Sans, Inter, sans-serif")),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color=TEXT_COLOR, family="Inter, sans-serif", size=12),
        height=height,
        margin=dict(t=46 if title else 24, b=28, l=24, r=20),
        legend=dict(
            bgcolor="rgba(19, 22, 25, 0.85)",
            bordercolor="#252B31",
            borderwidth=1,
            font=dict(color=TEXT_COLOR),
        ),
    )
    return fig


def create_sentiment_donut(counts: Dict[str, int], title: str = "Sentiment Breakdown") -> go.Figure:
    """Create a dark-themed donut chart for Positive / Neutral / Negative counts."""
    labels = ["Positive", "Neutral", "Negative"]
    values = [counts.get("Positive", 0), counts.get("Neutral", 0), counts.get("Negative", 0)]
    colors = [SENTIMENT_COLORS[lbl] for lbl in labels]

    fig = go.Figure(
        data=[
            go.Pie(
                labels=labels,
                values=values,
                hole=0.58,
                marker=dict(colors=colors, line=dict(color="#131619", width=3)),
                textinfo="percent+label",
                textfont=dict(color="#F2F4F5", size=12),
                hovertemplate="<b>%{label}</b><br>Reviews: %{value}<br>Share: %{percent}<extra></extra>",
            )
        ]
    )
    return _apply_dark_layout(fig, title=title, height=340)


def create_sentiment_bar(counts: Dict[str, int], title: str = "Predictions by Category") -> go.Figure:
    """Create a bar chart for predicted categories in green, slate, and red."""
    df_plot = pd.DataFrame(
        {
            "Sentiment": ["Positive (HIGH)", "Neutral (MEDIUM)", "Negative (LOW)"],
            "Count": [counts.get("Positive", 0), counts.get("Neutral", 0), counts.get("Negative", 0)],
            "Color": [SENTIMENT_COLORS["Positive"], SENTIMENT_COLORS["Neutral"], SENTIMENT_COLORS["Negative"]],
        }
    )

    fig = go.Figure(
        data=[
            go.Bar(
                x=df_plot["Sentiment"],
                y=df_plot["Count"],
                marker=dict(
                    color=df_plot["Color"],
                    line=dict(color="#0B0D0E", width=1.5),
                    cornerradius=6,
                ),
                text=df_plot["Count"],
                textposition="outside",
                textfont=dict(color=TEXT_COLOR),
                hovertemplate="<b>%{x}</b><br>Reviews: %{y}<extra></extra>",
            )
        ]
    )
    fig.update_xaxes(showgrid=False, linecolor=GRID_COLOR, tickfont=dict(color=MUTED_COLOR))
    fig.update_yaxes(gridcolor=GRID_COLOR, rangemode="tozero", title_text="Reviews", tickfont=dict(color=MUTED_COLOR))
    return _apply_dark_layout(fig, title=title, height=340)


def create_probability_bar(probabilities: Dict[str, float]) -> go.Figure:
    """Visualize Naive Bayes class probabilities for a single prediction."""
    ordered = [
        ("HIGH (Positive)", probabilities.get("HIGH", 0.0) * 100, SENTIMENT_COLORS["HIGH"]),
        ("MEDIUM (Neutral)", probabilities.get("MEDIUM", 0.0) * 100, SENTIMENT_COLORS["MEDIUM"]),
        ("LOW (Negative)", probabilities.get("LOW", 0.0) * 100, SENTIMENT_COLORS["LOW"]),
    ]

    fig = go.Figure(
        data=[
            go.Bar(
                y=[item[0] for item in ordered],
                x=[item[1] for item in ordered],
                orientation="h",
                marker=dict(color=[item[2] for item in ordered], cornerradius=6),
                text=[f"{item[1]:.1f}%" for item in ordered],
                textposition="outside",
                textfont=dict(color=TEXT_COLOR),
                hovertemplate="<b>%{y}</b><br>Model Probability: %{x:.2f}%<extra></extra>",
            )
        ]
    )
    fig.update_xaxes(range=[0, 114], gridcolor=GRID_COLOR, title_text="Model Probability (%)", tickfont=dict(color=MUTED_COLOR))
    fig.update_yaxes(showgrid=False, autorange="reversed", tickfont=dict(color=TEXT_COLOR))
    return _apply_dark_layout(fig, title="Class Probability Distribution (Multinomial NB)", height=240)


def create_rating_distribution_chart(df: pd.DataFrame) -> go.Figure:
    """Create an interactive bar chart of 1-5 star ratings in red, slate, and dark green."""
    rating_counts = df["rating"].value_counts().sort_index()
    ratings = [str(r) + " Star" + ("s" if r > 1 else "") for r in rating_counts.index]
    palette = ["#991B1B", "#B91C1C", "#64748B", "#15803D", "#14532D"]
    bar_colors = [palette[min(max(int(r) - 1, 0), 4)] for r in rating_counts.index]

    fig = go.Figure(
        data=[
            go.Bar(
                x=ratings,
                y=rating_counts.values,
                marker=dict(color=bar_colors, cornerradius=6, line=dict(color="#0B0D0E", width=1.5)),
                text=rating_counts.values,
                textposition="outside",
                textfont=dict(color=TEXT_COLOR),
                hovertemplate="<b>%{x}</b><br>Records: %{y}<extra></extra>",
            )
        ]
    )
    fig.update_xaxes(showgrid=False, tickfont=dict(color=MUTED_COLOR))
    fig.update_yaxes(gridcolor=GRID_COLOR, title_text="Review Count", tickfont=dict(color=MUTED_COLOR))
    return _apply_dark_layout(fig, title="Rating Distribution (1–5 Stars)", height=330)


def create_dataset_category_chart(df: pd.DataFrame) -> go.Figure:
    """Create a dark-themed donut chart of HIGH / MEDIUM / LOW categories in the dataset."""
    cat_counts = df["category"].value_counts()
    order = [c for c in ["HIGH", "MEDIUM", "LOW"] if c in cat_counts.index]
    label_map = {"HIGH": "HIGH (Positive)", "MEDIUM": "MEDIUM (Neutral)", "LOW": "LOW (Negative)"}

    fig = go.Figure(
        data=[
            go.Pie(
                labels=[label_map.get(c, c) for c in order],
                values=[int(cat_counts[c]) for c in order],
                hole=0.56,
                marker=dict(
                    colors=[SENTIMENT_COLORS[c] for c in order],
                    line=dict(color="#131619", width=3),
                ),
                textinfo="percent+label",
                textfont=dict(color="#F2F4F5", size=12),
                hovertemplate="<b>%{label}</b><br>Records: %{value}<br>Share: %{percent}<extra></extra>",
            )
        ]
    )
    return _apply_dark_layout(fig, title="Dataset Category Split", height=330)
