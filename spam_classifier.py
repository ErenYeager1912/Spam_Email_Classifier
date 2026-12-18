import csv
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

# Read sample emails from the CSV file
emails = []
labels = []

with open('emails.csv', 'r', encoding='utf-8') as file:
    reader = csv.DictReader(file)
    for row in reader:
        emails.append(row['message'])
        labels.append(row['label'])

# Convert email text into numbers
vectorizer = CountVectorizer()
email_numbers = vectorizer.fit_transform(emails)

# Train the machine learning model
model = MultinomialNB()
model.fit(email_numbers, labels)

# Get a message from the user
new_email = input('Enter an email or message: ')
new_email_numbers = vectorizer.transform([new_email])
prediction = model.predict(new_email_numbers)

if prediction[0] == 'spam':
    print('Result: This message is SPAM.')
else:
    print('Result: This message is NOT SPAM.')
