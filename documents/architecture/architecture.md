# System Architecture
## Social Media Intelligence Platform

**Project:** Nexvia Technology Internship  
**Developer:** Mukul Chakravorty  
**Domain:** Data Science | Machine Learning | NLP

---

## 1. Architecture Overview

The Social Media Intelligence Platform is designed to analyze social media conversations and extract meaningful insights using Natural Language Processing, Machine Learning, Topic Modelling, and Graph Analytics.

The architecture follows a modular analytics workflow consisting of data collection, preprocessing, analytical processing, result storage, and interactive visualization.

The current Streamlit application presents previously generated analytical outputs through an interactive dashboard.

## 2. High-Level System Architecture

The following diagram illustrates the overall logical architecture.

```mermaid
flowchart TD
    A["Reddit API"] --> C["Data Collection Layer"]
    B["YouTube API"] --> C

    C --> D["Raw Social Media Data"]
    D --> E["Text Preprocessing"]
    E --> F["Processed Dataset"]

    F --> G["Analytics Layer"]

    G --> H["Sentiment Analysis"]
    G --> I["Topic Modelling"]
    G --> J["Network Analysis"]
    G --> K["Misinformation Classification"]

    H --> L["Analytical Exports"]
    I --> L
    J --> L
    K --> L

    L --> M["Streamlit Dashboard"]
    M --> N["Interactive Analytics"]
```

## 3. Data Processing Architecture

This diagram represents the data processing workflow from collection to analytical outputs.

```mermaid
flowchart TD
    A["Social Media Sources"] --> B["Data Ingestion"]
    B --> C["Raw Data"]
    C --> D["Text Cleaning"]
    D --> E["Text Normalization"]
    E --> F["Processed Text"]
    F --> G["Feature Preparation"]
    G --> H["Analytical Models"]
    H --> I["Predictions and Results"]
    I --> J["CSV Exports"]
```

### Processing stages

| Stage | Description |
|---|---|
| Data Ingestion | Collection of social media content |
| Text Cleaning | Removal of unwanted text elements |
| Normalization | Standardization of textual data |
| Feature Preparation | Preparation of model inputs |
| Analytical Processing | Execution of NLP and ML workflows |
| Export | Storage of analytical results |

## 4. Component Architecture

The platform consists of independent analytical modules.

```mermaid
flowchart TB
    subgraph ING["Data Collection"]
        A["Reddit Collection"]
        B["YouTube Collection"]
    end

    subgraph PRE["Preprocessing"]
        C["Text Cleaning"]
        D["Language and Emoji Processing"]
    end

    subgraph ANA["Analytics Modules"]
        E["Sentiment Analysis"]
        F["BERTopic"]
        G["NetworkX / Neo4j"]
        H["LIAR Classification"]
    end

    subgraph VIS["Visualization"]
        I["CSV Analytical Exports"]
        J["Streamlit Dashboard"]
        K["Kibana Analytics"]
    end

    A --> C
    B --> C
    C --> D
    D --> E
    D --> F
    D --> G
    D --> H

    E --> I
    F --> I
    G --> I
    H --> I

    I --> J
```

**Implementation note:** Kibana is part of the project's Elasticsearch analytics environment. The supplied Streamlit application code reads CSV exports; it does not directly connect to Kibana.

## 5. Machine Learning and NLP Architecture

### 5.1 Sentiment Analysis

The platform uses multilingual sentiment analysis to classify social media comments into positive, neutral, and negative categories.

```mermaid
flowchart LR
    A["Social Media Comments"] --> B["Text Preprocessing"]
    B --> C["XLM-RoBERTa Model"]
    C --> D["Sentiment Prediction"]
    D --> E["Confidence Score"]
    E --> F["Sentiment CSV Export"]
```

### 5.2 Topic Modelling

BERTopic is used to discover recurring themes and patterns within the collected text.

```mermaid
flowchart TD
    A["Processed Comments"] --> B["Multilingual Embeddings"]
    B --> C["UMAP Dimensionality Reduction"]
    C --> D["HDBSCAN Clustering"]
    D --> E["Topic Representation"]
    E --> F["Topic Assignment"]
    F --> G["Topic Trends and Visualizations"]
```

### 5.3 Misinformation Classification

The misinformation detection experiment uses the LIAR dataset and machine learning classification techniques.

```mermaid
flowchart LR
    A["LIAR Dataset"] --> B["Text Preprocessing"]
    B --> C["TF-IDF Vectorization"]
    C --> D["Machine Learning Classifiers"]
    D --> E["Predicted Labels"]
    E --> F["Classification Evaluation"]
```

## 6. Graph Analytics Architecture

Network analysis represents relationships between social media entities and supports graph-based analytics.

```mermaid
flowchart TD
    A["Processed Interaction Data"] --> B["NetworkX Graph"]
    B --> C["Nodes and Relationships"]
    C --> D["Graph Metrics"]
    D --> E["PageRank Analysis"]
    D --> F["Community Detection"]
    E --> G["Analytical Exports"]
    F --> G
    G --> H["Neo4j Graph Database"]
```

The graph database stores community nodes and their relationships. Network analysis results are also exported for dashboard visualization.

## 7. Data Storage Architecture

The project uses different storage formats for intermediate data, analytical results, and model artifacts.

| Storage component | Purpose |
|---|---|
| `data/raw/` | Original collected datasets |
| `data/processed/` | Cleaned and transformed data |
| `outputs/exports/` | Analytical CSV exports |
| `outputs/figures/` | Generated visualizations |
| `models/` | Machine learning model artifacts |
| `neo4j_ss/` | Local Neo4j-related files |

### Dashboard input datasets

| Dataset | Dashboard functionality |
|---|---|
| `youtube_sentiment_analysis.csv` | Sentiment distribution |
| `topic_sentiment_counts.csv` | Topic-wise sentiment |
| `topic_modelled_comments.csv` | Topic-wise comment exploration |
| `pagerank_scores.csv` | Influential node analysis |
| `community_summary.csv` | Community analysis |
| `liar_test_predictions.csv` | Misinformation evaluation |

## 8. Application Architecture

The Streamlit application is implemented in:

`app/components/app.py`

It provides the following dashboard modules:

1. Platform Overview
2. Sentiment Analysis
3. Topic Modelling and Trend Analysis
4. Network Analysis
5. Misinformation Detection

The application loads precomputed CSV files using Pandas and presents the results using Streamlit charts, metrics, and data tables.

## 9. Deployment Architecture

The application is deployed through Streamlit Community Cloud and connected to GitHub.

```mermaid
flowchart TD
    A["Developer"] --> B["Git Repository"]
    B --> C["GitHub Repository"]
    C --> D["Streamlit Community Cloud"]
    D --> E["Python Environment"]
    E --> F["Streamlit Application"]
    F --> G["CSV Analytical Exports"]
    F --> H["Interactive Dashboard"]
```

**Deployment configuration:**

| Parameter | Configuration |
|---|---|
| Hosting | Streamlit Community Cloud |
| Source Control | GitHub |
| Branch | master |
| Entry Point | `app/components/app.py` |
| Runtime | Python 3.12 |
| Dependencies | requirements.txt |

## 10. Security Architecture

The project follows basic credential-management practices:

- API credentials are maintained in a local `.env` file.
- `.env` is excluded through `.gitignore`.
- API keys must not be committed to the public repository.
- Deployment secrets should be configured separately when required.

## 11. Performance and Scalability Considerations

- Batch processing is useful for handling large datasets.
- Precomputed analytical exports reduce dashboard computation.
- Separate analytical modules support modular development.
- Cloud deployment provides public access to the dashboard.
- Larger datasets and model workloads may require additional compute resources.

## 12. Limitations and Future Enhancements

Potential improvements include:

- Direct integration of live social media ingestion with the dashboard.
- Automated analytics pipeline execution.
- Expanded multilingual evaluation.
- Improved misinformation classification performance.
- Real-time Elasticsearch search integration.
- Automated graph analytics and monitoring.
- Centralized model and experiment tracking.

## 13. Conclusion

The architecture combines social media data collection, text processing, machine learning, topic discovery, graph analytics, and interactive visualization.

Its modular design provides a foundation for analyzing social media conversations and presenting analytical findings through a centralized dashboard.

---

**Document:** System Architecture  
**Project:** Social Media Intelligence Platform  
**Developer:** Mukul Chakravorty