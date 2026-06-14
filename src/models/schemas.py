from pydantic import BaseModel, Field, validator
from typing import List, Optional

class PreprocessRequest(BaseModel):
    text: str = Field(..., description="The input text to be preprocessed.")
    language: str = Field(..., description="Language of the text: 'en' or 'ar'.")
    lowercase: Optional[bool] = Field(True, description="Whether to lowercase the text.")
    remove_stopwords: Optional[bool] = Field(True, description="Whether to remove stopwords.")
    lemmatize: Optional[bool] = Field(False, description="Whether to lemmatize the text.")
    stemming: Optional[bool] = Field(False, description="Whether to stem the text.")
    remove_punctuation: Optional[bool] = Field(True, description="Whether to remove punctuation.")
    remove_urls: Optional[bool] = Field(True, description="Whether to remove URLs.")
    remove_emails: Optional[bool] = Field(True, description="Whether to remove email addresses.")
    remove_mentions: Optional[bool] = Field(False, description="Whether to remove social media mentions.")
    remove_hashtags: Optional[bool] = Field(False, description="Whether to remove hashtags.")
    remove_emojis: Optional[bool] = Field(False, description="Whether to remove emojis.")
    normalize_arabic: Optional[bool] = Field(True, description="Whether to normalize Arabic text.")

    @validator("language")
    def language_must_be_supported(cls, v):
        if v not in ("en", "ar"):
            raise ValueError("Language must be 'en' or 'ar'.")
        return v

    @validator("text")
    def text_must_not_be_empty(cls, v):
        if not v.strip():
            raise ValueError("Text must not be empty.")
        return v


class PreprocessResponse(BaseModel):
    original_text: str = Field(..., description="The original input text before preprocessing.")
    preprocessed_text: str = Field(..., description="The preprocessed version of the input text.")
    language: str = Field(..., description="Language that was used.")
    tokens: List[str] = Field(..., description="List of tokens after preprocessing.")
    preprocessing_steps: List[str] = Field(..., description="List of preprocessing steps applied.")
