import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords as nltk_stopwords
from nltk.stem import WordNetLemmatizer, PorterStemmer

from src.config.settings import ENGLISH_STOPWORDS, NEGATION_WORDS_EN, MIN_TOKEN_LENGTH
from src.models.schemas import PreprocessRequest
from src.utils.regex_cleaner import (
    remove_urls,
    remove_emails,
    remove_mentions,
    remove_hashtags,
    remove_emojis,
    remove_punctuation,
    remove_extra_whitespace
)
from src.utils.normalizer import normalize_text
from src.utils.logger import preprocessing_logger

# ── Download NLTK resources once ─────────────────────────────────
nltk.download("punkt",                      quiet=True)
nltk.download("punkt_tab",                  quiet=True)
nltk.download("stopwords",                  quiet=True)
nltk.download("wordnet",                    quiet=True)
nltk.download("averaged_perceptron_tagger", quiet=True)

# ── Build smart stopword set once ────────────────────────────────
STOPWORDS_EN = (ENGLISH_STOPWORDS | set(nltk_stopwords.words("english"))) - NEGATION_WORDS_EN

# ── Initialize NLP tools once ────────────────────────────────────
_lemmatizer = WordNetLemmatizer()
_stemmer    = PorterStemmer()


def process_english(req: PreprocessRequest) -> tuple[list[str], list[str]]:
    text  = req.text
    steps = []

    preprocessing_logger.info(f"English pipeline started | length={len(text)}")

    # Step 1 — Normalize Unicode
    text = normalize_text(text, "en")

    # Step 2 — Remove URLs and emails
    if req.remove_urls:
        text = remove_urls(text)
        text = remove_emails(text)
        steps.append("removed_urls_emails")

    # Step 3 — Remove mentions
    if req.remove_mentions:
        text = remove_mentions(text)
        steps.append("removed_mentions")

    # Step 4 — Remove hashtags
    if req.remove_hashtags:
        text = remove_hashtags(text)
        steps.append("removed_hashtags")

    # Step 5 — Remove emojis
    if req.remove_emojis:
        text = remove_emojis(text)
        steps.append("removed_emojis")

    # Step 6 — Lowercase
    if req.lowercase:
        text = text.lower()
        steps.append("lowercased")

    # Step 7 — Remove punctuation
    if req.remove_punctuation:
        text = remove_punctuation(text)
        steps.append("removed_punctuation")

    # Step 8 — Clean whitespace
    text = remove_extra_whitespace(text)

    # Step 9 — Tokenize (must be before stopword removal)
    tokens = word_tokenize(text)

    # Step 10 — Remove stopwords
    if req.remove_stopwords:
        tokens = [t for t in tokens if t not in STOPWORDS_EN]
        steps.append("removed_stopwords")

    # Step 11 — Filter short tokens
    tokens = [t for t in tokens if len(t) >= MIN_TOKEN_LENGTH]

    # Step 12 — Lemmatize OR Stem (never both)
    if req.lemmatize:
        tokens = [_lemmatizer.lemmatize(t) for t in tokens]
        steps.append("lemmatized")
    elif req.stemming:
        tokens = [_stemmer.stem(t) for t in tokens]
        steps.append("stemmed")

    preprocessing_logger.info(
        f"English pipeline done | tokens={len(tokens)} | steps={steps}"
    )

    return tokens, steps