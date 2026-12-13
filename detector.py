from langdetect import detect


# -----------------------------
# Language Detection
# -----------------------------
def detect_language(text):
    try:
        lang = detect(text)
        if lang not in ["en", "hi", "te"]:
            return "en"
        return lang
    except:
        return "en"


# -----------------------------
# Load Abusive Words
# -----------------------------
def load_abusive_words(language):

    files = {
        "en": "data/abusive_en.txt",
        "hi": "data/abusive_hi.txt",
        "te": "data/abusive_te.txt"
    }

    with open(files[language], "r", encoding="utf-8") as file:
        return file.read().splitlines()


# -----------------------------
# Load Suggestions from Files
# -----------------------------
def load_suggestions(language):

    files = {
        "en": "suggestions/suggest_en.txt",
        "hi": "suggestions/suggest_hi.txt",
        "te": "suggestions/suggest_te.txt"
    }

    suggestions = {}

    try:
        with open(files[language], "r", encoding="utf-8") as file:

            for line in file:

                if ":" in line:

                    word, sug = line.split(":", 1)

                    suggestions[word.strip().lower()] = [
                        s.strip() for s in sug.split(",")
                    ]

    except:
        pass

    return suggestions


# -----------------------------
# Find Abusive Words
# -----------------------------
def find_abusive_words(text, language):

    # convert input text to lowercase
    text = text.lower()

    abusive_words = load_abusive_words(language)
    suggestion_data = load_suggestions(language)

    found = []
    suggestions = {}

    for word in abusive_words:

        word_lower = word.lower()

        if word_lower in text:

            found.append(word)

            if word_lower in suggestion_data:
                suggestions[word] = suggestion_data[word_lower]

    return found, suggestions