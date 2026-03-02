import uuid
from fastapi import FastAPI, UploadFile, File, HTTPException
from pathlib import Path
from app.models import UploadResponse, ResumeData
from app.services.parser import extract_text
from app.services.llm_service import extract_resume_data
from app.utils.logger import logger

UPLOAD_DIR = Path("data/uploads")
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

app = FastAPI(title="Resume Parser API")

DATABASE = {}  # Replace with DB in production


@app.post("/api/upload", response_model=UploadResponse)
async def upload_resume(file: UploadFile = File(...)):
    try:
        if not file.filename.endswith((".pdf", ".docx")):
            raise HTTPException(status_code=400, detail="Only PDF/DOCX allowed")

        document_id = str(uuid.uuid4())
        file_path = UPLOAD_DIR / f"{document_id}_{file.filename}"

        with open(file_path, "wb") as f:
            f.write(await file.read())

        logger.info(f"File saved: {file_path}")

        text = extract_text(file_path)
        extracted_json = extract_resume_data(text)

        resume_data = ResumeData(**extracted_json)
        DATABASE[document_id] = resume_data

        return UploadResponse(
            document_id=document_id,
            extracted_data=resume_data
        )

    except Exception as e:
        logger.error(str(e))
        raise HTTPException(status_code=500, detail="Processing failed")


@app.get("/api/resume/{document_id}", response_model=ResumeData)
def get_resume(document_id: str):
    if document_id not in DATABASE:
        raise HTTPException(status_code=404, detail="Resume not found")
    return DATABASE[document_id]
@app.get("/")
def root():
    return {"message": "Resume Parser API is running"}