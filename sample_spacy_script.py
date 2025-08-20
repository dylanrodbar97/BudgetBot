import spacy

# Load spaCy model
nlp = spacy.load("en_core_web_sm")

# Sample text
text = "SpaCy is a powerful tool for natural language processing."

# --- spaCy ---
print("spaCy Analysis:")
doc = nlp(text)
for token in doc:
    print(f"{token.text:<15} POS: {token.pos_}")