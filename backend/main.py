from fastapi import FastAPI, File, UploadFile, HTTPException, Form
from pydantic import BaseModel
from typing import List, Optional
import os
import json
import io
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from fastapi.middleware.cors import CORSMiddleware
import PyPDF2

# Load environment variables
load_dotenv()

# Initialize FastAPI
app = FastAPI(title="AI Resume Analyzer API")

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Permits all origins for development
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize LLM (Groq)
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
if not GROQ_API_KEY:
    print("WARNING: GROQ_API_KEY not found in .env")

llm = ChatGroq(
    temperature=0.1,
    model_name="llama-3.3-70b-versatile",
    groq_api_key=GROQ_API_KEY
)

# Data models
class ResumeInput(BaseModel):
    resume_text: str
    job_description: Optional[str] = ""

# SYSTEM PROMPT: AI Career Strategist & ATS Matcher
SYSTEM_PROMPT = """
You are a senior HR recruitment expert and ATS (Applicant Tracking System) strategist.
Analyze the provided resume text against the job description (if provided) and extract data into a VALID JSON format.

DIRECTIONS:
1. EXTRACT: Name, Skills (as list), Experience (as summary), and Education.
2. EVALUATE: Provide a Score (1-10) for general resume quality.
3. ATS MATCH (CRITICAL):
   - match_score: If a job description is provided, calculate a match percentage (0-100%). If not, return "N/A".
   - missing_keywords: List 3-5 critical keywords from the job description missing in the resume.
4. FEEDBACK: Exactly 3 Strengths, 3 Weaknesses, and 3 specific Suggestions.
5. VALIDATION: Return ONLY valid JSON. If any information is missing, use "Not provided" or [].

JSON STRUCTURE:
{
  "name": "",
  "skills": [],
  "experience": "",
  "education": "",
  "score": "",
  "match_score": "",
  "missing_keywords": [],
  "strengths": [],
  "weaknesses": [],
  "suggestions": []
}
"""

def extract_text_from_pdf(file_content: bytes) -> str:
    """Extracts text from a PDF file using PyPDF2."""
    try:
        pdf_reader = PyPDF2.PdfReader(io.BytesIO(file_content))
        text = ""
        for page in pdf_reader.pages:
            text += page.extract_text() or ""
        return text
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Failed to extract text from PDF: {str(e)}")

async def run_analysis(resume_text: str, job_description: str = ""):
    """Common logic with robust JSON validation and fallback."""
    if not resume_text.strip():
        raise HTTPException(status_code=400, detail="Resume text is empty.")

    try:
        # Create the AI message context
        prompt_content = f"Resume Text:\n{resume_text}"
        if job_description:
            prompt_content += f"\n\nJob Description for Comparison:\n{job_description}"

        messages = [
            ("system", SYSTEM_PROMPT),
            ("human", prompt_content)
        ]
        
        response = llm.invoke(messages)
        raw_content = response.content.strip()
        
        # --- ROBUST JSON CLEANING LAYER ---
        # 1. Strip markdown code blocks
        if "```json" in raw_content:
            raw_content = raw_content.split("```json")[1].split("```")[0].strip()
        elif "```" in raw_content:
            raw_content = raw_content.split("```")[1].split("```")[0].strip()
        
        # 2. Try parsing
        try:
            return json.loads(raw_content)
        except json.JSONDecodeError:
            # 3. Fallback: Try a more aggressive clean (removing leading/trailing non-JSON chars)
            start_idx = raw_content.find('{')
            end_idx = raw_content.rfind('}')
            if start_idx != -1 and end_idx != -1:
                cleaned_content = raw_content[start_idx:end_idx+1]
                return json.loads(cleaned_content)
            else:
                raise ValueError("No JSON structure found in response")

    except Exception as e:
        print(f"Analysis Error: {str(e)}")
        # --- FALLBACK RESPONSE ---
        return {
            "name": "Error during analysis",
            "skills": [],
            "experience": "Technical failure",
            "education": "Technical failure",
            "score": "0",
            "strengths": ["System stability"],
            "weaknesses": ["Parsing failure"],
            "suggestions": ["Please try again with simpler text or contact support."],
            "error": f"LLM Coordination Error: {str(e)}"
        }

@app.post("/analyze-resume")
async def analyze_resume(input_data: ResumeInput):
    """Endpoint for analyzing pasted text."""
    return await run_analysis(input_data.resume_text, input_data.job_description)

@app.post("/analyze-resume-pdf")
async def analyze_resume_pdf(file: UploadFile = File(...), job_description: Optional[str] = Form("")):
    """Endpoint for analyzing uploaded PDF files."""
    if not file.filename.endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF files are supported.")
    
    content = await file.read()
    resume_text = extract_text_from_pdf(content)
    return await run_analysis(resume_text, job_description)

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
