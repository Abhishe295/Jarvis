
from nltk.tokenize import word_tokenize
import nltk
nltk.download('punkt')
nltk.download('punkt_tab')  

text = "Can you open code editor for me"
words = word_tokenize(text.lower())
print(words)