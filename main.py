from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
import pdfplumber

app = FastAPI()

# Allow frontend requests
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "Backend running"}

@app.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):
    text = ""

    try:
        with pdfplumber.open(file.file) as pdf:
            for page in pdf.pages[:3]:
                page_text = page.extract_text()
                if page_text:
                    text += page_text

        # Simple dummy quiz based on extracted text
        questions = [
            {
                "id": 1,
                "question": "What is C language?",
                "options": [
                    "Programming Language",
                    "Database",
                    "Operating System",
                    "Browser"
                ],
                "answer": 0  # Index of "Programming Language"
            },
            {
                "id": 2,
                "question": "Who developed C language?",
                "options": [
                    "Dennis Ritchie",
                    "Guido van Rossum",
                    "James Gosling",
                    "Bjarne Stroustrup"
                ],
                "answer": 0  # Index of "Dennis Ritchie"
            }
        ]

        return {"questions": questions}

    except Exception as e:
        return {"questions": []}