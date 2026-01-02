from fastapi import FastAPI, UploadFile, File
from services.parser import extract_text_from_pdf
from services.skill_extractor import extract_skills
import os
import shutil

app = FastAPI()

UPLOAD_DIR = "resumes";
os.makedirs(UPLOAD_DIR, exist_ok=True)

@app.get("/")
def root():
    return {"message":"backend is running"}

@app.post("/upload-resume/")
async def upload_resume(file: UploadFile = File(...)):
    if not file.filename.endswith(".pdf"):
        return {"error": "Only PDF resumes allowed"}

    file_path = os.path.join(UPLOAD_DIR, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    extracted_text = extract_text_from_pdf(file_path)
    skills = extract_skills(extracted_text)
    return {
        "filename": file.filename,
        "skills_found": skills
    }
