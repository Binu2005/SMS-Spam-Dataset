import re

def clean_text(text):
    # Convert text to lowercase
    text = str(text).lower()

    # Replace URLs
    text = re.sub(r'https?://\S+|www\.\S+', ' url ', text)

    # Replace numbers
    text = re.sub(r'\d+', ' number ', text)

    # Remove special characters
    text = re.sub(r'[^a-z\s]', ' ', text)

    # Remove extra spaces
    text = re.sub(r'\s+', ' ', text).strip()

    return text