import nltk
import re
import string  
# Download required NLTK resources (run once)
import ssl
ssl._create_default_https_context = ssl._create_unverified_context
nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('stopwords')
nltk.download('wordnet')
nltk.download('omw-1.4')

from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer, WordNetLemmatizer

#input text
text = ("My name is Quyen. My email is myquyen0207209@gmail.com."
"I am a high school student who enjoys learning English and meeting new people."
"I am friendly, responsible, and careful."
"In my free time, I like reading books, listening to music, and practicing English with my friends.")
print ("Original Text:\n", text)
print("-" * 60)

#tokenization
tokens = word_tokenize(text)
print("Tokens:\n", tokens)
print("-" * 60)
#lowercasing
lowercased_tokens = [token.lower() for token in tokens]
print("Lowercased Tokens:\n", lowercased_tokens)
print("-" * 60)
#stopword removal
stop_words = set(stopwords.words('english'))
filtered_tokens = [token for token in lowercased_tokens if token not in stop_words]
print("Filtered Tokens (Stopwords Removed):\n", filtered_tokens)
print("-" * 60)
#lemmatization
lemmatizer = WordNetLemmatizer()
lemmatized_tokens = [lemmatizer.lemmatize(token) for token in filtered_tokens]
print("Lemmatized Tokens:\n", lemmatized_tokens)
print("-" * 60)
#punctuation removal
punctuation_removed_tokens = [token for token in lemmatized_tokens if token not in string.punctuation]
print("Punctuation Removed Tokens:\n", punctuation_removed_tokens)
#Text normalization function
def normalize_text(text):
    # Tokenization
    tokens = word_tokenize(text)
    # Lowercasing
    lowercased_tokens = [token.lower() for token in tokens]
    # Stopword removal
    stop_words = set(stopwords.words('english'))
    filtered_tokens = [token for token in lowercased_tokens if token not in stop_words]
    # Lemmatization
    lemmatizer = WordNetLemmatizer()
    lemmatized_tokens = [lemmatizer.lemmatize(token) for token in filtered_tokens]
    # Punctuation removal
    punctuation_removed_tokens = [token for token in lemmatized_tokens if token not in string.punctuation]
    return punctuation_removed_tokens
# Example usage of the normalization function
normalized_tokens = normalize_text(text)
print("-" * 60)
print("Normalized Tokens from Function:\n", normalized_tokens)
print("-" * 50)
print("REGEX EXTRACTION")

# Name
name_pattern = r"My name is ([A-Z][a-zA-ZÀ-ỹ\s]+)"
name = re.findall(name_pattern, text)

# Age
age_pattern = r"(\d{1,2}) years old"
age = re.findall(age_pattern, text)

# Email
email_pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
email = re.findall(email_pattern, text)

print("Name:", name)
print("Age:", age)
print("Email:", email)