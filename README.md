FAKE NEWS DETECTOR

Project Overview

Fake News Detector is a machine learning project designed to classify news articles as either REAL or FAKE. The system uses Natural Language Processing (NLP) techniques and a Logistic Regression model trained on a dataset of real and fake news articles.

The project includes:

* Dataset preparation scripts
* Machine learning model training
* Model serialization using Joblib
* Command-line prediction interface
* Streamlit web application for interactive predictions

Project Structure

app.py
Streamlit web application that allows users to paste a news article and receive a prediction with a confidence score.

Fake-News-Detector.py
Main machine learning training script. It loads the dataset, preprocesses the text, trains the model, evaluates performance, and saves the trained model and vectorizer.

predict.py
Command-line prediction program that continuously accepts user input and predicts whether the article is real or fake.

prepare-data.py
Combines the Fake.csv and True.csv datasets into a single dataset and saves the processed file as data/news.csv.

keggle.py
Downloads the Fake and Real News Dataset from Kaggle using KaggleHub.

main.py
Basic entry-point script.

data/news.csv
Prepared dataset used for training the model.

fake_news_model.pkl
Saved Logistic Regression model.

tfidf_vectorizer.pkl
Saved TF-IDF vectorizer used to transform text into numerical features.

Dataset

The project uses the Fake and Real News Dataset available on Kaggle.

Dataset Contents:

* Fake news articles
* Real news articles
* Article titles
* Article text
* Labels indicating whether the article is FAKE or REAL

Data Preparation Process

1. Download the dataset using KaggleHub.
2. Load Fake.csv and True.csv.
3. Add labels:

   * FAKE for fake articles
   * REAL for real articles
4. Merge both datasets.
5. Keep the title, text, and label columns.
6. Save the final dataset as data/news.csv.

Text Preprocessing

Before training and prediction, the text is cleaned by:

* Converting all text to lowercase
* Removing URLs
* Removing special characters
* Removing numbers and punctuation
* Removing extra whitespace

Machine Learning Pipeline

1. Load the dataset.
2. Combine article title and article text.
3. Split data into training and testing sets.
4. Convert text into numerical features using TF-IDF.
5. Train a Logistic Regression classifier.
6. Evaluate model performance.
7. Save the trained model and vectorizer.

Model Configuration

Vectorizer:

* TF-IDF Vectorizer
* English stop words removed
* Maximum document frequency: 0.7
* Minimum document frequency: 2
* N-gram range: 1 to 2
* Maximum features: 5000

Classifier:

* Logistic Regression
* Maximum iterations: 1000

Evaluation Metrics

The training script calculates:

* Accuracy Score
* Classification Report
* Confusion Matrix
* 5-Fold Cross Validation Score

Running the Project

Step 1: Install Dependencies

Required packages:

* pandas
* scikit-learn
* joblib
* matplotlib
* seaborn
* streamlit
* kagglehub

Step 2: Download Dataset

Run:

python keggle.py

Step 3: Prepare Dataset

Run:

python prepare-data.py

Step 4: Train Model

Run:

python Fake-News-Detector.py

This generates:

* fake_news_model.pkl
* tfidf_vectorizer.pkl

Step 5: Command-Line Prediction

Run:

python predict.py

Enter any news article and receive:

* Prediction
* Confidence Score

Step 6: Launch Web Application

Run:

streamlit run app.py

Features

* Machine learning-based fake news detection
* Natural language preprocessing
* Logistic Regression classification
* TF-IDF feature extraction
* Confidence score reporting
* Streamlit user interface
* Command-line interface
* Model persistence using Joblib

Example Output

Prediction: REAL
Confidence: 97.42%

or

Prediction: FAKE
Confidence: 94.15%

Technology Stack

Programming Language:

* Python

Machine Learning:

* Scikit-Learn

Data Processing:

* Pandas

Visualization:

* Matplotlib
* Seaborn

Web Interface:

* Streamlit

Model Storage:

* Joblib

Future Improvements

* Deep learning models using LSTM or Transformers
* Real-time news verification
* API integration for automated news analysis
* Support for multiple languages
* Enhanced text preprocessing
* Explainable AI predictions
* News source credibility scoring

Author

This project was created as a machine learning and natural language processing solution for detecting fake news articles and helping users evaluate the credibility of online information.
