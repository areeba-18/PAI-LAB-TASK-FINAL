# 🐦 Twitter Sentiment Analysis using NLP

**Lab Manual Task 9: Natural Language Processing**

## 📋 Project Overview

This Jupyter notebook implements **Twitter Sentiment Analysis** using complete NLP techniques covered in the lab manual:

- ✅ Tokenization
- ✅ Stopwords Removal
- ✅ Stemming & Lemmatization
- ✅ Sentiment Analysis (TextBlob + VADER)
- ✅ Text Classification using ML

## 📁 Files

```
Task_9/
├── Twitter_Sentiment_Analysis.ipynb     ← Main analysis notebook
├── twitter_training.csv                 ← Dataset (5000+ tweets)
├── requirements.txt                     ← Dependencies
└── README.md                            ← This file
```

## 🎯 What's Covered

### Part 1-2: Data Loading & Exploration

- Load Twitter sentiment dataset
- Explore sentiment distribution
- Analyze topics and patterns

### Part 3: Text Preprocessing

- **Tokenization**: Split text into individual words
- **Stopwords Removal**: Remove "is", "the", "and", etc.
- **Lemmatization**: Convert "running" → "run", "better" → "good"
- **Cleaning**: Remove URLs, special characters, convert to lowercase

### Part 4-5: Traditional Sentiment Analysis

- **TextBlob**: Uses polarity (-1 to 1) and subjectivity (0 to 1)
- **VADER**: Sentiment Intensity Analyzer for social media text

### Part 6: Analysis Comparison

- Compare TextBlob vs VADER vs Actual sentiment
- Calculate accuracy metrics

### Part 7-8: Machine Learning

- **Vectorization**: TF-IDF feature extraction
- **Train-Test Split**: 80-20 split with stratification
- **Naive Bayes**: Fast probabilistic classifier
- **Logistic Regression**: Linear classification model

### Part 9: Model Evaluation

- Precision, Recall, F1-Score metrics
- Confusion matrices for both models
- Detailed classification reports

### Part 10: Visualizations

- Sentiment distribution across methods
- Polarity/compound score distributions
- Confusion matrix heatmaps
- Model performance comparison

### Part 11: Testing

- Predict sentiment on custom tweets
- Show confidence scores

### Part 12: Summary & Insights

- Complete analysis overview
- Key findings and learning outcomes

## 🚀 Setup & Run

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Download NLTK Data

```python
import nltk
nltk.download('punkt')
nltk.download('stopwords')
nltk.download('wordnet')
nltk.download('vader_lexicon')
```

### 3. Run Notebook

```bash
jupyter notebook Twitter_Sentiment_Analysis.ipynb
```

## 📊 Dataset Structure

**twitter_training.csv:**

- Column 1: ID
- Column 2: Topic (e.g., Borderlands, Apple, etc.)
- Column 3: Sentiment (Positive, Negative, Neutral)
- Column 4: Tweet text

## 🎓 Key NLP Concepts

### Tokenization

Breaking text into individual words:

```
"I love NLP" → ["I", "love", "NLP"]
```

### Stopwords

Common words that don't add meaning:

```
"is", "the", "in", "and", "a" → Usually filtered out
```

### Stemming

Reduces to root form (may not be valid):

```
playing → play
running → run
played → play
```

### Lemmatization

Converts to valid grammar form:

```
running → run
better → good
was → be
```

### Sentiment Analysis

Identifies emotions in text:

- **Positive**: Happy, Satisfied, Good
- **Negative**: Angry, Disappointed, Bad
- **Neutral**: Informative, No clear sentiment

### Text Classification

Assigns predefined labels using ML models:

```
Input: "This product is terrible!"
Output: [Negative]
```

## 📈 Expected Results

**TextBlob Accuracy:** ~60-70%  
**VADER Accuracy:** ~65-75%  
**Naive Bayes Accuracy:** ~75-80%  
**Logistic Regression Accuracy:** ~80-85%

_Exact results depend on dataset and preprocessing_

## 💻 Short Variable Names Used (Pakistani Dev Style)

```python
df       = DataFrame
sent     = sentiment
txt      = text
tb_sent  = TextBlob sentiment
vd_sent  = VADER sentiment
vec      = vectorizer
mdl      = model
pred     = prediction
acc      = accuracy
ldr      = loader
rmv      = remove
toks     = tokens
stmd     = stemmed
lmtzd    = lemmatized
fltrd    = filtered
trn      = training
tst      = test
```

## 🔧 Customization

### Change Dataset

Replace `twitter_training.csv` with your own CSV file (format: id, topic, sentiment, text)

### Adjust Model Parameters

```python
# In Part 7 - TF-IDF
vec = TfidfVectorizer(max_features=5000, stop_words='english')

# In Part 8 - Logistic Regression
lr_mdl = LogisticRegression(max_iter=1000, random_state=42)
```

### Add More Models

- Support Vector Machines (SVM)
- Random Forest
- Gradient Boosting
- Deep Learning (Neural Networks)

## 📚 Resources

- [GeeksforGeeks NLP Tutorial](https://www.geeksforgeeks.org/natural-language-processing-nlp-tutorial)
- [NLTK Documentation](https://www.nltk.org)
- [TextBlob Documentation](https://textblob.readthedocs.io)
- [Scikit-learn Documentation](https://scikit-learn.org)

## ✅ Checklist

- [x] Tokenization implemented
- [x] Stopwords removal implemented
- [x] Lemmatization implemented
- [x] TextBlob sentiment analysis
- [x] VADER sentiment analysis
- [x] Machine learning models (Naive Bayes + Logistic Regression)
- [x] Model evaluation metrics
- [x] Visualizations (8+ charts)
- [x] Custom tweet prediction
- [x] Summary & Insights

## 🇵🇰 Pakistani Developer Notes

Code written in clean, efficient style:

- Short, meaningful variable names
- Clear function definitions
- Proper error handling
- Easy to understand and modify
- Uses best practices for data science

---

**Developed for**: Programming for Artificial Intelligence Lab  
**By**: AI/ML Developer  
**Date**: 2026  
**Mazay Se Code Kiya** ✅
