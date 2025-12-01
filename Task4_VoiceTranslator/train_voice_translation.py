# train_voice_translation.py
import pandas as pd
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
import joblib

def normalize_text(s):
    return re.sub(r'[^a-zA-Z ]', '', str(s).lower()).strip()

def main():
    df = pd.read_csv("eng_hi_phrases.csv")
    df['eng_norm'] = df['English'].apply(normalize_text)
    df = df.reset_index(drop=True)
    df['label'] = df.index

    vectorizer = TfidfVectorizer(ngram_range=(1,2))
    X = vectorizer.fit_transform(df['eng_norm'])
    y = df['label'].values

    model = LogisticRegression(max_iter=1000)
    model.fit(X, y)

    translations = df.set_index('label')[['English','Hindi']].to_dict(orient='index')

    joblib.dump(vectorizer, "vectorizer.joblib")
    joblib.dump(model, "model.joblib")
    joblib.dump(translations, "translations.joblib")

    print("Training done. Saved vectorizer.joblib, model.joblib, translations.joblib")

if __name__ == "__main__":
    main()
