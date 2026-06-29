# 🎬 India's Got Latent – YouTube Comment Analytics Dashboard

## 📌 Project Overview

This project analyzes audience reactions to **India's Got Latent Season 2 Episode 1** by collecting YouTube comments using the **YouTube Data API v3**. The project performs data cleaning, sentiment analysis, influencer detection, contestant analysis, and engagement analytics, and presents the results through an interactive **Streamlit Dashboard**.

The objective is to understand:

* Audience sentiment towards the episode
* Most discussed influencers
* Most discussed contestants
* Overall engagement patterns
* Performance-wise audience reactions

---

## 🚀 Features

### 📥 Data Collection

* Fetches comments using **YouTube Data API v3**
* Retrieves:

  * Comment
  * Author
  * Likes
  * Reply Count
  * Published Date
  * Video Information

---

### 🧹 Data Cleaning

* Removes duplicate comments
* Removes URLs
* Removes HTML tags
* Removes emojis
* Removes punctuation and symbols
* Removes unnecessary spaces
* Expands common internet abbreviations
* Normalizes text to lowercase

---

### 😊 Sentiment Analysis

* VADER Sentiment Analyzer
* Sentiment Categories:

  * Positive
  * Neutral
  * Negative
* Sentiment Score calculation

---

### 🌟 Influencer Analysis

Analyzes audience reactions towards:

* Samay Raina
* Alia Bhatt
* Sharvari
* Ashish Solanki

Metrics:

* Total Mentions
* Total Engagement
* Average Sentiment
* Top Comments

---

### 🎭 Contestant (Act Character) Analysis

Analyzes comments related to:

* Suhasini
* Gajendra Puri
* Sukrut Deo
* Avinash Agarwal (Donald Trump Impersonation)

Metrics:

* Comment Count
* Sentiment Distribution
* Total Engagement
* Most Discussed Performer

---

### 📊 Dashboard

Interactive Streamlit Dashboard containing:

* Act Performance Dashboard
* Influencer Dashboard
* Engagement Analysis
* Sentiment Analysis
* Top Comments
* Performance Metrics

---

## 🛠 Technologies Used

* Python
* Pandas
* NumPy
* Matplotlib
* Streamlit
* NLTK (VADER)
* YouTube Data API v3

---


## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/Reenu-67/YouTube--Comment-Analytics-Dashboard.git

Move into the project directory:

```bash
cd India-Got-Latent-Analytics
```

Install dependencies:

```bash
pip install pandas numpy matplotlib seaborn nltk scikit-learn emoji google-api-python-client streamlit
```

Run the Streamlit dashboard:

```bash
streamlit run app.py
```

---

## 📈 Dashboard Features

### 🎭 Act Dashboard

* Engagement by Contestant
* Average Sentiment
* Top Comments
* Performance Metrics

### 🌟 Influencer Dashboard

* Engagement Comparison
* Sentiment Comparison
* Most Discussed Influencers
* Top Audience Comments

---

## 📊 Key Insights

* Audience sentiment is predominantly positive for Episode 1.
* Samay Raina receives the highest audience engagement among influencers.
* Donald Trump impersonation by Avinash Agarwal generated significant audience discussion.
* Engagement is driven by humorous and memorable performances.
* Likes and replies provide a useful indicator of audience interaction alongside sentiment.

---


## 🔮 Future Improvements

* Real-time YouTube comment analysis
* Automatic topic modeling
* Keyword extraction
* Word Cloud generation
* Time-series engagement analysis
* Multi-episode comparison
* Advanced NLP using Transformer models
* Deployment on Streamlit Cloud

---


## ⭐ If you found this project useful, consider giving it a star!
