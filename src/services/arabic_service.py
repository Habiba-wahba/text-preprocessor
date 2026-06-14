import re
from pyarabic import araby
from src.config.settings import ARABIC_STOPWORDS, NEGATION_WORDS_AR, MIN_TOKEN_LENGTH
from src.models.schemas import PreprocessRequest
from src.utils.regex_cleaner import remove_urls, remove_emails, remove_mentions, remove_hashtags, remove_emojis, remove_extra_whitespace
from src.utils.normalizer import normalize_text
from src.utils.logger import preprocessing_logger

STOPWORDS_AR = ARABIC_STOPWORDS - NEGATION_WORDS_AR

def process_arabic(req: PreprocessRequest) -> tuple[list[str], list[str]]:
    text = req.text
    steps = []
    preprocessing_logger.info(f"Arabic pipeline started | length={len(text)}")
    text = normalize_text(text, "ar")
    if req.remove_urls:
        text = remove_urls(text)
        text = remove_emails(text)
        steps.append("removed_urls_emails")
    if req.remove_mentions:
        text = remove_mentions(text)
        steps.append("removed_mentions")
    if req.remove_hashtags:
        text = remove_hashtags(text)
        steps.append("removed_hashtags")
    if req.remove_emojis:
        text = remove_emojis(text)
        steps.append("removed_emojis")
    if req.normalize_arabic:
        text = araby.normalize_alef(text)
        text = araby.normalize_hamza(text)
        text = araby.strip_tashkeel(text)
        text = araby.strip_tatweel(text)
        steps.append("normalized_arabic")
    text = re.sub(r"[^\u0600-\u06FF\s\d]", " ", text)
    text = remove_extra_whitespace(text)
    tokens = araby.tokenize(text)
    if req.remove_stopwords:
        tokens = [t for t in tokens if t not in STOPWORDS_AR]
        steps.append("removed_stopwords")
    tokens = [t for t in tokens if len(t) >= MIN_TOKEN_LENGTH]
    if req.stemming:
        tokens = [araby.light_stem(t) for t in tokens]
        steps.append("stemmed")
    preprocessing_logger.info(f"Arabic pipeline done | tokens={len(tokens)} | steps={steps}")
    return tokens, steps
