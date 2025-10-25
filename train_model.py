import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.pipeline import Pipeline
import joblib
import os

# Create model directory
os.makedirs('model', exist_ok=True)

# Sample dataset for demonstration
sample_data = {
    'URL': [
        'https://www.google.com',
        'https://www.github.com',
        'https://www.stackoverflow.com',
        'https://www.microsoft.com',
        'https://www.apple.com',
        'https://www.amazon.com',
        'https://www.facebook.com',
        'https://www.twitter.com',
        'https://www.linkedin.com',
        'https://www.youtube.com',
        'https://www.netflix.com',
        'https://www.spotify.com',
        'https://www.instagram.com',
        'https://www.reddit.com',
        'https://www.wikipedia.org',
        'https://www.paypal.com',
        'https://www.ebay.com',
        'https://www.craigslist.org',
        'https://www.booking.com',
        'https://www.airbnb.com',
        # Phishing examples
        'https://goog1e.com',
        'https://faceb00k.com',
        'https://paypa1.com',
        'https://amaz0n.com',
        'https://app1e.com',
        'https://micros0ft.com',
        'https://githu6.com',
        'https://y0utube.com',
        'https://netf1ix.com',
        'https://sp0tify.com',
        'https://instagr4m.com',
        'https://redd1t.com',
        'https://wik1pedia.org',
        'https://eb4y.com',
        'https://book1ng.com',
        'https://airb4nb.com',
        'https://suspicious-site.com',
        'https://fake-bank.com',
        'https://phishing-example.com',
        'https://malicious-link.com'
    ],
    'Label': [
        0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,  # Legitimate
        1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1   # Phishing
    ]
}

# Create DataFrame
data = pd.DataFrame(sample_data)

# Using the 'URL' column
X = data['URL']
y = data['Label']

print(f"Training dataset: {len(X)} samples")
print(f"Legitimate URLs: {sum(y == 0)}")
print(f"Phishing URLs: {sum(y == 1)}")

# Simple text-based pipeline
model = Pipeline([
    ('vectorizer', CountVectorizer(analyzer='char_wb', ngram_range=(3,5))),
    ('clf', RandomForestClassifier(n_estimators=100, random_state=42))
])

model.fit(X, y)
joblib.dump(model, 'model/url_model.pkl')
print("✅ Model trained and saved to model/url_model.pkl")

# Test the model
test_urls = [
    'https://www.google.com',
    'https://goog1e.com',
    'https://www.github.com',
    'https://githu6.com'
]

print("\nTesting model:")
for url in test_urls:
    prediction = model.predict([url])[0]
    result = "Phishing" if prediction == 1 else "Legitimate"
    print(f"{url} -> {result}")
