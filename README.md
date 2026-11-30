# 🌐 Social Media Intelligence Platform

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.12-blue?logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Machine%20Learning-Scikit--learn-orange" />
  <img src="https://img.shields.io/badge/NLP-XLM--RoBERTa-purple" />
  <img src="https://img.shields.io/badge/Topic%20Modeling-BERTopic-green" />
  <img src="https://img.shields.io/badge/Graph-Neo4j-blue" />
  <img src="https://img.shields.io/badge/Search-Elasticsearch-yellow" />
  <img src="https://img.shields.io/badge/Dashboard-Kibana-orange" />
  <img src="https://img.shields.io/badge/Status-Development-yellow" />
</p>

<h3 align="center">
An End-to-End Social Media Analytics, Sentiment Intelligence & Misinformation Detection Platform
</h3>

<p align="center">
  <b>Transforming social media conversations into actionable intelligence.</b>
</p>

<p align="center">
  <a href="#-project-overview">Overview</a> •
  <a href="#-key-features">Features</a> •
  <a href="#-system-architecture">Architecture</a> •
  <a href="#-technology-stack">Tech Stack</a> •
  <a href="#-results--analytics">Results</a> •
  <a href="#-installation--setup">Installation</a> •
  <a href="#-limitations">Limitations</a>
</p>

---

## 📌 Project Overview

The **Social Media Intelligence Platform** is an integrated analytics solution designed to collect, process, analyze, and visualize social media conversations.

The platform combines Natural Language Processing (NLP), Machine Learning, Topic Modelling, Graph Analytics, and Search Technologies to extract meaningful insights from social media data.

It focuses on understanding public sentiment, identifying emerging discussion topics, analyzing interaction networks, and experimenting with misinformation classification.

The current implementation includes YouTube comment analytics, multilingual sentiment analysis, BERTopic modelling, Neo4j graph analytics, Elasticsearch indexing, and interactive Kibana dashboards.

## 🎯 Project Objectives

- Collect social media data using available APIs.
- Clean and preprocess unstructured text.
- Perform multilingual sentiment classification.
- Discover discussion topics and trends over time.
- Analyze interaction networks using graph analytics.
- Experiment with misinformation classification.
- Index social media records for efficient search.
- Build interactive dashboards for data exploration.



## 🚀 Live Demo

## 🚀 Live Demo

[Launch Social Media Intelligence Platform](https://nexvia-social-media-intelligence-cxwujyc8py4frwrstcaabn.streamlit.app/)

Explore the live interactive dashboard for social media sentiment analysis, topic modeling, network analytics, and misinformation insights.


## 🚀 Key Features

| Module | Description | Technology |
|---|---|---|
| Data Collection | Social media comment collection | Python, APIs |
| Text Preprocessing | Cleaning and normalization | Pandas, Python |
| Sentiment Analysis | Multilingual sentiment classification | XLM-RoBERTa |
| Topic Modelling | Topic discovery and trend analysis | BERTopic |
| Network Analysis | Interaction graph construction | NetworkX |
| Graph Database | Graph storage and analytics | Neo4j |
| Misinformation Detection | Six-class classification experiment | TF-IDF, Logistic Regression |
| Search & Indexing | Document indexing and retrieval | Elasticsearch |
| Visualization | Interactive analytics dashboard | Kibana |

## 🏗️ System Architecture:

The platform follows a modular analytics architecture with independent processing and analytics components.

**Workflow:**

1. **Data Sources:** Reddit and YouTube.
2. **Data Collection:** API-based collection of social media content.
3. **Text Preprocessing:** Cleaning and normalization of collected text.
4. **Analytics Modules:**
   - Multilingual Sentiment Analysis using XLM-RoBERTa.
   - Topic Discovery and Trend Analysis using BERTopic.
   - Misinformation Classification using TF-IDF and machine learning.
5. **Network Analytics:** Interaction graph analysis, PageRank and community detection using NetworkX and Neo4j.
6. **Search and Indexing:** Elasticsearch for document indexing and search.
7. **Visualization:** Kibana dashboards and a Streamlit-based interactive application.

**Note:** Neo4j graph analytics and Elasticsearch search operate as separate components within the platform.
```text
         SOCIAL MEDIA DATA SOURCES
             Reddit / YouTube
                    |
                    v
             DATA COLLECTION
                    |
                    v
          TEXT PREPROCESSING
                    |
          +---------+----------+
          |         |          |
          v         v          v
      SENTIMENT   TOPIC     MISINFORMATION
      ANALYSIS    MODELLING  CLASSIFICATION
          |         |          |
          +---------+----------+
                    |
                    v
             NETWORK ANALYSIS
                    |
                    v
                  NEO4J
                    |
                    v
             ELASTICSEARCH
                    |
                    v
              KIBANA
                    |
                    v
          INTERACTIVE DASHBOARD
```

*Note: This is a logical representation of the analytics workflow. Individual modules may execute independently.*

## 🧰 Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python 3.12 |
| Data Analysis | Pandas, NumPy |
| Visualization | Matplotlib, Seaborn |
| NLP | Hugging Face Transformers |
| Sentiment Model | CardiffNLP XLM-RoBERTa |
| Topic Modelling | BERTopic |
| Embeddings | Sentence Transformers |
| Dimensionality Reduction | UMAP |
| Clustering | HDBSCAN |
| Machine Learning | Scikit-learn |
| Text Vectorization | TF-IDF |
| Graph Analytics | NetworkX |
| Graph Database | Neo4j |
| Search Engine | Elasticsearch |
| Dashboard | Kibana |
| Development | Jupyter Notebook, VS Code |

## 📊 Results & Analytics

### 1. Sentiment Analysis

A multilingual XLM-RoBERTa model was applied to the collected YouTube comments.

**Dataset summary:**

| Sentiment | Comments | Percentage |
|---|---:|---:|
| Negative | 220 | 36.42% |
| Positive | 204 | 33.77% |
| Neutral | 180 | 29.80% |
| **Total** | **604** | **100%** |

The collected sample showed a slightly higher proportion of negative sentiment.

These are model-generated predictions and have not been independently validated against manually labelled ground truth.

### 2. Topic Modelling

BERTopic was used to discover discussion topics from multilingual text embeddings.

- Unique comments used: 573
- Non-outlier assignments: 451
- Outlier comments: 122
- Discovered clusters: 27
- Outlier share: 21.29%

Topic analysis was also used to explore discussion patterns over time.

### 3. Graph Analytics

The interaction graph was constructed using NetworkX and imported into Neo4j.

| Metric | Result |
|---|---:|
| Total Nodes | 67,180 |
| Directed Relationships | 339,643 |
| Nodes with PageRank Scores | 67,180 |
| Nodes with Community Assignments | 67,180 |
| Detected Communities | 787 |

PageRank scores and community assignments were exported and imported into the Neo4j graph database.

### 4. Misinformation Classification

The LIAR dataset was used for a six-class misinformation classification experiment.

**Baseline model:** TF-IDF + Logistic Regression

| Metric | Result |
|---|---:|
| Training Records | 11,553 |
| Validation Accuracy | 24.14% |
| Test Records | 1,283 |
| Test Accuracy | 23.85% |

The baseline model demonstrates the initial classification workflow but has limited predictive performance. Further feature engineering and model experimentation are required.

### 5. Elasticsearch & Kibana

YouTube comment records were indexed in Elasticsearch and explored using Kibana.

The dashboard includes:

- Sentiment Distribution
- Daily Comment Volume
- Monthly Sentiment Trends
- Average Sentiment Confidence
- Top 10 Videos by Likes
- Total Comments Indexed
- Interactive Sentiment Filter

The verified Elasticsearch index contained 1,811 documents during the integration checks. The dashboard subsequently displayed 1,113 records under its configured data view and filters. These counts reflect different observed stages or scopes of the data and should not be treated as identical.

## 📸 Dashboard Preview

The Kibana dashboard provides an interactive view of social media sentiment and engagement patterns.

**Dashboard screenshots:** Add your actual screenshots in the `outputs/figures/` directory and link them here once saved.

Example:

```markdown
![Social Media Intelligence Dashboard](outputs/figures/social_media_dashboard.png)
```

## 📁 Project Structure

```text
DS-02_Social_media_intelligence_platform/
│
├── notebooks/
│   ├── 02_data_collection.ipynb
│   ├── 03_data_preprocessing.ipynb
│   ├── 04_sentiment_analysis.ipynb
│   ├── 05_topic_modelling.ipynb
│   ├── 06_network_analysis.ipynb
│   ├── 07_misinformation_detection.ipynb
│   ├── 08_comment_collection.ipynb
│   ├── 09_bertopic_topic_modeling.ipynb
│   ├── 10_neo4j_graph_analytics.ipynb
│   └── 11_elasticsearch_integration.ipynb
│
├── outputs/
│   ├── exports/
│   ├── figures/
│   ├── graphs/
│   └── reports/
│
├── src/
│   ├── ingestion/
│   ├── preprocessing/
│   ├── sentiment/
│   ├── topic_modelling/
│   ├── network_analysis/
│   ├── misinformation/
│   └── utils/
│
├── test/
│
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

*The structure above is an abbreviated representation. Refer to the actual repository for all files and directories.*

## ⚙️ Installation & Setup

### Prerequisites

- Python 3.12
- Git
- Jupyter Notebook or VS Code
- Neo4j Desktop
- Elasticsearch and Kibana access

### 1. Clone the Repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd DS-02_Social_media_intelligence_platform
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate on Windows:

```bash
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a local `.env` file and configure the credentials required by your integrations.

Example variable names:

```env
YOUTUBE_API_KEY=your_youtube_api_key
ELASTICSEARCH_URL=your_elasticsearch_endpoint
ELASTICSEARCH_API_KEY=your_elasticsearch_api_key
```

Do not share or commit real API credentials.

### 5. Run the Notebooks

Open the notebooks directory in Jupyter Notebook or VS Code and execute the relevant analysis workflows.

Neo4j and Elasticsearch integrations require their respective services and credentials to be configured.

## 🧪 Testing & Validation

The project includes validation through:

- Dataset shape and missing-value checks.
- Sentiment prediction distribution checks.
- Topic modelling output inspection.
- Graph node and relationship count verification.
- PageRank and community assignment verification.
- Elasticsearch index and document count checks.
- Kibana filter and visualization testing.

Detailed test results and performance measurements should be documented in the final project reports.

## ⚠️ Limitations

- Sentiment predictions require independent ground-truth validation.
- BERTopic can produce generic or overlapping clusters.
- The baseline misinformation classifier has limited accuracy.
- Data collection volume varies with source availability and API constraints.
- Dashboard counts depend on the indexed records and selected time filters.
- Graph metrics depend on the constructed interaction network.

## 🔮 Future Enhancements

- Improve misinformation detection through additional models and feature engineering.
- Evaluate sentiment predictions using manually annotated samples.
- Improve topic coherence and topic interpretation.
- Expand data collection across additional social platforms.
- Develop a unified application interface.
- Automate periodic data ingestion and dashboard refreshes.

## 🔐 Security

- API credentials must remain in `.env`.
- `.env` must be excluded from Git commits.
- Never publish passwords, API keys, or private service credentials.
- Use `.env.example` with placeholder values when documenting required configuration.

##  Acknowledgements

- Cardiff NLP for the multilingual sentiment model.
- Hugging Face Transformers ecosystem.
- BERTopic and Sentence Transformers communities.
- LIAR dataset by William Yang Wang.
- Neo4j and Elastic ecosystems.

---


## 👨‍💻 Project Author & Developer

**Mukul Chakravorty**  
*Data Scientist | Machine Learning Engineer*

I designed and developed this Social Media Intelligence Platform as part of the Nexvia Technology Internship Project.

My work involved building an end-to-end analytics solution, integrating data collection pipelines, natural language processing, machine learning models, graph analytics, search technologies, and interactive dashboards.

### Key Contributions & Ownership

- Designed the overall project architecture and modular workflow.
- Implemented social media data collection and text preprocessing.
- Developed multilingual sentiment analysis using XLM-RoBERTa.
- Performed topic discovery and trend analysis using BERTopic.
- Built misinformation classification experiments using TF-IDF and machine learning.
- Implemented network analytics, PageRank, and community detection.
- Integrated Neo4j, Elasticsearch, and Kibana.
- Developed an interactive Streamlit application.
- Prepared project documentation, evaluation results, and visualizations.

### Technical Interests

Data Science · Machine Learning · Natural Language Processing · Generative AI · Data Analytics · Graph Analytics

**Project:** Social Media Intelligence Platform  
**Organization:** Nexvia Technology Internship

*Designed, developed, and documented by Mukul Chakravorty.*

<p align="center">
  <b>Built as part of the Nexvia Internship Project</b>
  <br>
  Social Media Intelligence Platform
</p>
