import pandas as pd
import pickle
import spacy
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, accuracy_score

df = pd.read_csv("base_tratada - base_tratada.csv", usecols = ["product_name", "site_category_lv1"])
df = df.dropna()
print(f"Total de registros: {len(df)}")
print(f"Categorias: {df['site_category_lv1'].nunique()}")

# Carregar o modelo de linguagem do spaCy
nlp = spacy.blank("pt")

def preprocess(text:str) -> str:
    """Tokeniza, minuscula e remove pontuacao/espacos extras."""
    doc = nlp(str(text).lower())
    tokens = [t.text for t in doc if not t.is_punct and not t.is_space]
    return " ".join(tokens)

print("Pré-processando os textos...")
df["product_name"] = df["product_name"].apply(preprocess)

df[['product_name', 'site_category_lv1']].head()

xtrain, xtest, ytrain, ytest = train_test_split(
    df["product_name"], df['site_category_lv1'],
    test_size=0.2, random_state=42, stratify=df['site_category_lv1']
)
print(f'Treino: {len(xtrain)} | Teste: {len(xtest)}')