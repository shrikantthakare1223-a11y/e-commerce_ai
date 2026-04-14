import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

data = pd.read_csv("dataset.csv")

X = data["product"]
y = data["category"]

vectorizer = CountVectorizer()

X_vec = vectorizer.fit_transform(X)

model = MultinomialNB()

model.fit(X_vec,y)

def predict_category(text):

    vec = vectorizer.transform([text])

    return model.predict(vec)[0]