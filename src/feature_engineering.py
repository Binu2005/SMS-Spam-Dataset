from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer

from src.preprocessing import clean_text


def prepare_tfidf_data(df):

    # Remove rows with missing messages or labels
    df = df.dropna(subset=['message', 'label']).copy()

    # Clean SMS messages
    X = df['message'].astype(str).apply(clean_text)

    # Convert labels into numbers
    y = df['label'].map({'ham': 0, 'spam': 1})

    if y.isna().any():
        raise ValueError("Unexpected label found.")

    # Split dataset into training and testing data
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42,
        stratify=y
    )

    # Convert text into numerical features using TF-IDF
    tfidf = TfidfVectorizer(
        max_features=5000,
        ngram_range=(1, 2),
        min_df=2
    )

    X_train_tfidf = tfidf.fit_transform(X_train)
    X_test_tfidf = tfidf.transform(X_test)

    return X_train_tfidf, X_test_tfidf, y_train, y_test, tfidf