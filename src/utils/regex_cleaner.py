import re


def remove_urls(text: str) -> str:
    url_pattern = re.compile(r'https?://\S+|www\.\S+')
    return url_pattern.sub('', text)

def remove_emails(text: str) -> str:
    email_pattern = re.compile(r'\S+@\S+\.\S+')
    return email_pattern.sub('', text)

def remove_mentions(text: str) -> str:
    mention_pattern = re.compile(r'@\w+')
    return mention_pattern.sub('', text)

def remove_hashtags(text: str) -> str:
    hashtag_pattern = re.compile(r'#\w+')
    return hashtag_pattern.sub('', text)

def remove_emojis(text: str) -> str:
    emoji_pattern = re.compile(
        r'['
        r'\U0001F600-\U0001F64F'
        r'\U0001F300-\U0001F5FF'
        r'\U0001F680-\U0001F6FF'
        r'\U0001F700-\U0001F77F'
        r'\U0001F780-\U0001F7FF'
        r'\U0001F800-\U0001F8FF'
        r'\U0001F900-\U0001F9FF'
        r'\U0001FA00-\U0001FA6F'
        r'\U0001FA70-\U0001FAFF'
        r'\u2600-\u26FF'
        r'\u2700-\u27BF'
        r']+', flags=re.UNICODE)
    return emoji_pattern.sub('', text)

def remove_punctuation(text: str) -> str:
    # Keep Arabic characters untouched
    punctuation_pattern = re.compile(r'[^\w\s\u0600-\u06FF]')
    return punctuation_pattern.sub('', text)

def remove_extra_whitespace(text: str) -> str:
    return re.sub(r'\s+', ' ', text).strip()