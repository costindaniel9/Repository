import string
import re

def process_text(filepath):
    with open(filepath, 'r', encoding='utf-8') as file:
        text = file.read()
    
    text = text.translate(str.maketrans('', '', string.punctuation))
    text = text.lower()
    text = re.sub(r'\s+', ' ', text).strip()
    
    return text

if __name__ == '__main__':
    text = process_text('input.txt')
    # Funcționalitatea 5: Afișare la consolă
    print("Rezultatul procesat este:")
    print(text)
