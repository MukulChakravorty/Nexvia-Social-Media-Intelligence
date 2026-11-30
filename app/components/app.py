
import streamlit as st

st.set_page_config(
    page_title="Nexvia Social Media Intelligence",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Social Media Intelligence Platform")
st.caption("Nexvia Technology Internship Project")

st.divider()

st.subheader("Platform Overview")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Indexed Documents", "1,815")

with col2:
    st.metric("Sentiment Categories", "3")

with col3:
    st.metric("Data Sources", "Reddit & YouTube")

st.divider()

st.subheader("Project Modules")

st.markdown("""
- **Data Collection:** Reddit and YouTube
- **Text Processing:** Cleaning and preprocessing
- **Sentiment Analysis:** Multilingual sentiment classification
- **Topic Modeling:** BERTopic
- **Network Analysis:** Neo4j graph analytics
- **Misinformation Detection:** TF-IDF-based classification
- **Search & Analytics:** Elasticsearch and Kibana
""")

st.info(
    "Dashboard interface initialized. "
    "Connect the project datasets and analytics modules next."
)



# ==========================================
# SENTIMENT ANALYSIS DASHBOARD
# ==========================================

import pandas as pd
from pathlib import Path

st.divider()
st.header("📊 Sentiment Analysis")

# Locate project root
project_root = Path(__file__).resolve().parents[2]

sentiment_file = (
    project_root
    / "outputs"
    / "exports"
    / "youtube_sentiment_analysis.csv"
)

if sentiment_file.exists():

    sentiment_df = pd.read_csv(sentiment_file)

    # Display dataset information
    st.subheader("Sentiment Dataset")
    st.write("Total records:", len(sentiment_df))

    # Calculate sentiment distribution
    sentiment_counts = (
        sentiment_df["sentiment"]
        .value_counts()
        .reindex(["positive", "neutral", "negative"], fill_value=0)
    )

    # Calculate percentages
    sentiment_percentages = (
        sentiment_counts / sentiment_counts.sum() * 100
    ).round(2)

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Sentiment Distribution")
        st.bar_chart(sentiment_counts)

    with col2:
        st.subheader("Sentiment Percentages")
        st.dataframe(
            sentiment_percentages.rename("Percentage (%)"),
            use_container_width=True
        )

    st.subheader("Recent Sentiment Records")
    st.dataframe(
        sentiment_df[
            ["comment_text", "sentiment", "confidence"]
        ].head(10),
        use_container_width=True
    )

else:
    st.error("Sentiment dataset not found. Check the CSV file path.")




# ==========================================
# TOPIC MODELING & TREND ANALYSIS
# ==========================================

import pandas as pd
from pathlib import Path

st.divider()
st.header("Topic Modeling & Trend Analysis")

project_root = Path(__file__).resolve().parents[2]
export_dir = project_root / "outputs" / "exports"

topic_sentiment_path = export_dir / "topic_sentiment_counts.csv"
topic_comments_path = export_dir / "topic_modelled_comments.csv"

if topic_sentiment_path.exists() and topic_comments_path.exists():

    topic_sentiment = pd.read_csv(topic_sentiment_path)
    topic_comments = pd.read_csv(topic_comments_path)

    st.subheader("Topic-wise Sentiment Distribution")

    st.bar_chart(
        topic_sentiment.set_index("topic_name")[
            ["Negative", "Neutral", "Positive"]
        ]
    )

    st.subheader("Topic Summary")
    st.dataframe(topic_sentiment, use_container_width=True)

    st.subheader("Topic-wise Comments")

    if "topic_name" in topic_comments.columns:
        selected_topic = st.selectbox(
            "Select a topic",
            sorted(topic_comments["topic_name"].dropna().unique())
        )

        filtered_comments = topic_comments[
            topic_comments["topic_name"] == selected_topic
        ]

        display_columns = [
            col for col in [
                "comment_text", "sentiment",
                "confidence", "topic_name"
            ]
            if col in filtered_comments.columns
        ]

        st.dataframe(
            filtered_comments[display_columns].head(20),
            use_container_width=True
        )

else:
    st.warning("Topic modeling export files not found.")




# ==========================================
# NETWORK ANALYSIS
# ==========================================

st.divider()
st.header("Network Analysis")

pagerank_path = export_dir / "pagerank_scores.csv"
community_path = export_dir / "community_summary.csv"

if pagerank_path.exists() and community_path.exists():

    pagerank_df = pd.read_csv(pagerank_path)
    community_df = pd.read_csv(community_path)

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Graph Nodes", "67,180")

    with col2:
        st.metric("Graph Relationships", "339,643")

    st.subheader("Top 10 Influential Nodes")

    top_nodes = pagerank_df.nlargest(10, "pagerank")

    st.bar_chart(
        top_nodes.set_index("node_id")["pagerank"]
    )

    st.subheader("Community Size Distribution")

    st.bar_chart(
        community_df.set_index("community_id")["node_count"]
    )

    st.subheader("PageRank Results")
    st.dataframe(top_nodes, use_container_width=True)

    st.subheader("Community Summary")
    st.dataframe(community_df.head(20), use_container_width=True)

else:
    st.warning("Network analysis export files not found.")



# ==========================================
# MISINFORMATION DETECTION
# ==========================================

st.divider()
st.header("Misinformation Detection")

liar_path = (
    project_root
    / "notebooks"
    / "outputs"
    / "exports"
    / "liar_test_predictions.csv"
)

if liar_path.exists():

    liar_df = pd.read_csv(liar_path)

    liar_df["is_correct"] = (
        liar_df["is_correct"]
        .astype(str)
        .str.strip()
        .str.lower()
        .map({"true": True, "false": False})
    )

    total = len(liar_df)
    correct = int(liar_df["is_correct"].sum())
    incorrect = total - correct
    accuracy = correct / total if total else 0

    c1, c2, c3 = st.columns(3)

    c1.metric("Test Records", f"{total:,}")
    c2.metric("Correct Predictions", f"{correct:,}")
    c3.metric("Test Accuracy", f"{accuracy:.2%}")

    st.subheader("Actual vs Predicted Labels")

    comparison = pd.crosstab(
        liar_df["actual_label"],
        liar_df["predicted_label"]
    )

    st.dataframe(comparison, use_container_width=True)

    st.subheader("Prediction Results")

    st.dataframe(
        liar_df.head(50),
        use_container_width=True
    )

else:
    st.warning("LIAR test prediction file not found.")

