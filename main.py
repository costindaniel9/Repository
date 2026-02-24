import string

def process_text(filepath):
    with open(filepath, 'r', encoding='utf-8') as file:
        text = file.read()
    
    text = text.translate(str.maketrans('', '', string.punctuation))
    
    return text

if __name__ == '__main__':
    text = process_text('input.txt')
