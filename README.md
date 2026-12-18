# Spam Email Classifier

A beginner-friendly Python machine learning project that predicts whether a message is **Spam** or **Not Spam**.

## Technologies Used
- Python
- Pandas-free CSV handling with the built-in `csv` module
- Scikit-learn
- CountVectorizer
- Multinomial Naive Bayes

## Project Files
- `spam_classifier.py` - trains the model and predicts whether a new message is spam.
- `emails.csv` - small sample dataset containing spam and normal messages.
- `requirements.txt` - required Python library.

## How to Run

1. Install Python.
2. Open a terminal in this project folder.
3. Install the required library:

```bash
pip install -r requirements.txt
```

4. Run the program:

```bash
python spam_classifier.py
```

5. Type an email or message when prompted. The program displays whether it is Spam or Not Spam.

## Note
This project uses a small sample dataset for learning purposes. It is a basic demonstration and should not be used as a production email security filter.
