from fastapi import APIRouter, HTTPException
from src.models.schemas import PreprocessRequest, PreprocessResponse
from src.services.english_service import process_english
from src.services.arabic_service import process_arabic
from src.utils.logger import access_logger, error_logger

router = APIRouter()

@router.post("/preprocess", response_model=PreprocessResponse)
def preprocess(req: PreprocessRequest):
    access_logger.info(f"Request received | lang={req.language} | length={len(req.text)}")

    try:
        if req.language == "en":
            tokens, steps = process_english(req)
        elif req.language == "ar":
            tokens, steps = process_arabic(req)
        else:
            raise HTTPException(
                status_code=400,
                detail="Unsupported language. Use 'en' or 'ar'."
            )

        processed_text = " ".join(tokens)

        access_logger.info(f"Request completed | steps={steps}")

        return PreprocessResponse(
            original_text=req.text,
            preprocessed_text=processed_text,
            language=req.language,
            tokens=tokens,
            preprocessing_steps=steps
        )

    except HTTPException:
        raise
    except Exception as e:
        error_logger.error(f"Unexpected error: {str(e)}", exc_info=True)
        raise HTTPException(status_code=500, detail="Internal server error.")
    
    