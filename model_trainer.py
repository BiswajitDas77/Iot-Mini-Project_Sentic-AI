import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.metrics import classification_report
import joblib
import os

def train_model(dataset_path="dataset.csv"):
    if not os.path.exists(dataset_path):
        from data_helper import generate_synthetic_dataset
        generate_synthetic_dataset(dataset_path)

    df = pd.read_csv(dataset_path)
    
    print(f"Dataset size: {len(df)}")
    print(f"Class distribution:\n{df['sentiment'].value_counts()}\n")
    
    X = df['text']
    y = df['sentiment']

    # Improved vectorization:
    # - unigrams + bigrams + trigrams for catching "not good", "waste of money", etc.
    # - sublinear_tf for better weighting
    # - no stop_word removal to preserve negations like "not", "don't"
    # - min_df=1 to keep all terms from our curated dataset
    vectorizer = TfidfVectorizer(
        ngram_range=(1, 3),
        sublinear_tf=True,
        min_df=1,
        max_features=10000
    )
    X_tfidf = vectorizer.fit_transform(X)

    # Split for evaluation
    X_train, X_test, y_train, y_test = train_test_split(
        X_tfidf, y, test_size=0.2, random_state=42, stratify=y
    )

    # Improved model with balanced class weights and higher C for tighter fit
    model = LogisticRegression(
        max_iter=2000,
        C=5.0,
        class_weight='balanced',
        solver='lbfgs',
        multi_class='multinomial'
    )
    model.fit(X_train, y_train)

    # Evaluation
    y_pred = model.predict(X_test)
    print("=== Test Set Classification Report ===")
    print(classification_report(y_test, y_pred))

    # Cross-validation
    scores = cross_val_score(model, X_tfidf, y, cv=5, scoring='accuracy')
    print(f"5-Fold CV Accuracy: {scores.mean():.4f} (+/- {scores.std():.4f})")

    # Retrain on full dataset for production
    model.fit(X_tfidf, y)
    
    # Quick sanity checks
    test_phrases = [
        "its bad", "its good", "its okay", "love it", "hate it",
        "not good", "waste of money", "amazing", "terrible", "meh",
        "this is fine", "worst ever", "best ever", "do not buy"
    ]
    print("\n=== Sanity Check (Final Model) ===")
    for phrase in test_phrases:
        vec = vectorizer.transform([phrase])
        pred = model.predict(vec)[0]
        probs = model.predict_proba(vec)[0]
        conf = max(probs)
        print(f"  '{phrase}' -> {pred} ({conf:.2%})")

    # Save artifacts
    joblib.dump(vectorizer, 'vectorizer.pkl')
    joblib.dump(model, 'sentiment_model.pkl')
    
    print("\nModel training complete. Vectorizer and Model saved.")

if __name__ == "__main__":
    train_model()
