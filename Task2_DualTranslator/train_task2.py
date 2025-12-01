import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.linear_model import LogisticRegression
import joblib

# Load dataset
data = pd.read_csv("eng_french_hindi.csv")

# Features (English), Labels (row number)
X_texts = data["English"].str.lower()
y = data.index

# Vectorize
vectorizer = CountVectorizer()
X = vectorizer.fit_transform(X_texts)

# Train model
model = LogisticRegression(max_iter=1000)
model.fit(X, y)

# Save model and dictionary
joblib.dump(vectorizer, "vectorizer.joblib")
joblib.dump(model, "model.joblib")
joblib.dump(data, "translations.joblib")

print("Training complete! Files saved: vectorizer.joblib, model.joblib, translations.joblib")
