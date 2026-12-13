# Abusive Text Detector

A Flask-based web application that identifies abusive words in text using Natural Language Processing (NLP) and automatic language detection.

## Project Overview

The Abusive Text Detector is designed to identify potentially abusive language in user-provided text. It supports English, Hindi, and Telugu text and provides language-specific suggestions to encourage more respectful communication.

## Technologies Used

- Python
- Flask
- Natural Language Processing (NLP)
- langdetect
- HTML
- CSS

## Features

- Detects potentially abusive words in text.
- Supports English, Hindi, and Telugu.
- Automatically detects the input language.
- Highlights detected abusive words.
- Provides severity classification.
- Displays an abuse score.
- Maintains text analysis history locally.
- Provides language-specific suggestions.

## Project Structure

```text
abusive_predictor/
│
├── data/
│   ├── abusive_en.txt
│   ├── abusive_hi.txt
│   └── abusive_te.txt
│
├── static/
│   └── style.css
│
├── suggestions/
│   ├── suggest_en.txt
│   ├── suggest_hi.txt
│   └── suggest_te.txt
│
├── templates/
│   ├── history.html
│   └── index.html
│
├── app.py
├── detector.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Setup

1. Clone the repository:

```bash
git clone https://github.com/sahithyasain dla-collab/abusive_predictor.git
```

2. Navigate to the project folder:

```bash
cd abusive_predictor
```

3. Install the required dependencies:

```bash
pip install -r requirements.txt
```

4. Run the application:

```bash
python app.py
```

5. Open the local address displayed in your terminal in a web browser.

## Learning Outcomes

- Practical experience with Python and Flask.
- Understanding basic NLP techniques.
- Working with multilingual text processing.
- Building a web application using HTML and CSS.

## Author

## Author

**Sahithya Saindla**

B.Tech Computer Science Engineering
(AI & ML) Student

- GitHub: https://github.com/Sahithya Saindla
- LinkedIn: https://www.linkedin.com/in/sahithya-saindla-6b687a410
