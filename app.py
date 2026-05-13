from flask import Flask, render_template, request
import joblib
import re
import nltk
import os
from nltk.corpus import stopwords
from nltk.stem.porter import PorterStemmer

# Download stopwords if not already present
nltk.download('stopwords', quiet=True)

app = Flask(__name__)

# Load the trained model and vectorizer
model = joblib.load('model.pkl')
vectorizer = joblib.load('vectorizer.pkl')

def preprocess(text):
    # Remove special characters and numbers
    text = re.sub('[^a-zA-Z]', ' ', text)
    text = text.lower()
    text = text.split()
    # Remove stopwords and apply stemming
    ps = PorterStemmer()
    text = [ps.stem(word) for word in text if word not in stopwords.words('english')]
    text = ' '.join(text)
    return text

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    news = request.form['news_text']

    # Preprocess the input text
    processed = preprocess(news)

    # Vectorize using the saved TF-IDF vectorizer
    input_data = vectorizer.transform([processed])

    # Make prediction
    prediction = model.predict(input_data)[0]

    if prediction == 1:
        result = "REAL NEWS"
        result_class = "real"
    else:
        result = "FAKE NEWS"
        result_class = "fake"

    return render_template('index.html', prediction=result, result_class=result_class, news=news)

if __name__ == '__main__':
    app.run(debug=True)
