"""TF-IDF (uni+bigramas) + LogisticRegression.

Escolha: regressão logística é rápida, interpretável (coeficientes por termo),
fornece probabilidades (útil para sugerir categoria com confiança) e funciona
bem em texto curto com dataset pequeno — melhor que LinearSVC aqui, que não
dá probabilidade nativa.
"""
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from .text import clean_text
def build_pipeline():
    return Pipeline([
        ("tfidf", TfidfVectorizer(preprocessor=clean_text, ngram_range=(1,2), min_df=1, sublinear_tf=True)),
        ("clf", LogisticRegression(max_iter=1000, C=10, class_weight="balanced")),
    ])
def predict_text(model, text: str):
    clean_text(text)  # valida entrada vazia
    proba=model.predict_proba([text])[0]
    idx=proba.argmax()
    return model.classes_[idx], float(proba[idx])
