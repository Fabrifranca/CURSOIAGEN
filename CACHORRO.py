import spacy

# carrega em português
nlp = spacy.load("pt_core_news_sm")

# texto de exemplo
texto = "O cachorro cagou em cima do gato."

# processa o texto
doc = nlp(texto)

# itera sobre os tokens
for token in doc:
    print(f"Texto:{token.text}")
    print(f"Lema:{token.lemma_}")
    print(f"Classe gramatical:{token.pos_}")
    print('-' * 22)

# Exibe entidades nomeadas (FORA do loop)
print("\nEntidades nomeadas:")
for ent in doc.ents:
    print(f"- {ent.text} ({ent.label_})")