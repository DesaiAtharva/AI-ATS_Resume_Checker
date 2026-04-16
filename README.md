# 🤖 Smart AI Resume Analyzer (ATS Matching + AI Evaluation)

![Python](https://img.shields.io/badge/Python-3.13-blue)
![Next.js](https://img.shields.io/badge/Next.js-React-black)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-green)

---

## 🚀 Overview

An AI-powered Resume Analyzer that goes beyond basic parsing — it evaluates resumes like a professional recruiter and compares them with job descriptions using ATS-style matching.

Built using **FastAPI**, **Next.js**, and **Groq (Llama 3.3)**, this system provides structured insights, scoring, and actionable improvements to help users optimize their resumes.

---

## ❓ Why This Project?

Most resume tools only extract information.

This system is different:
- It **evaluates** resumes like an HR expert
- It **compares** resumes with job descriptions (ATS logic)
- It provides **real, actionable improvements**

👉 Goal: Build a **real-world AI product**, not just a demo

---

## 🚀 Features

- 📄 Resume Upload (PDF + Text)
- 🧠 AI-based Information Extraction
- 📊 Resume Score (1–10)
- 🎯 ATS Match Score (%)
- ⚠️ Missing Keywords Detection
- 📈 Strengths & Weakness Analysis
- 💡 Actionable Suggestions
- 🎨 Premium UI (Black + Gold Glassmorphism)

---

## 🏗️ Tech Stack

- **Backend**: FastAPI (Python)
- **Frontend**: Next.js, React, MUI
- **AI Model**: Groq (Llama 3.3 - 70B)
- **PDF Processing**: PyPDF2

---

## 🏗️ Architecture

User → Frontend (Next.js)  
      → Backend (FastAPI)  
      → LLM (Groq - Llama 3.3)  
      → Response (Structured JSON)

---

## 🔌 API Endpoints

- `POST /analyze-resume` → Analyze resume + job description
- `POST /upload-pdf` → Extract text from PDF

---

## 🧠 Key Learnings

- LLMs are probabilistic → outputs must be validated
- Structured JSON output requires strong prompt design
- AI evaluation is harder than generation
- Prompt = control layer for AI behavior

---

## 🎥 Live Demo



https://github.com/user-attachments/assets/3135c4eb-c66c-45d9-b26e-ffcefbb9b2e2




---

## 📸 Screenshots

<img width="1893" height="901" alt="image" src="https://github.com/user-attachments/assets/a73b3504-e06f-40b5-9925-2d93aede1e17" />
z<img width="1887" height="906" alt="image" src="https://github.com/user-attachments/assets/705720aa-e065-4e85-983e-7824b2738997" />
<img width="1875" height="839" alt="image" src="https://github.com/user-attachments/assets/ee096988-1973-4118-9a79-f19bf36f9e83" />
<img width="1869" height="860" alt="image" src="https://github.com/user-attachments/assets/bfb6b2bc-0dd3-4645-b935-b408beefc772" />
<img width="1886" height="827" alt="image" src="https://github.com/user-attachments/assets/e2da548a-dc8b-4fc0-9920-d7551fb867a1" />






---

## 🚀 Future Improvements

- 📊 Better ATS scoring algorithm
- 🧾 PDF report generation
- 👤 User login & history tracking
- ✍️ AI-powered resume rewriting
- 📚 Skill gap → course recommendations

---

## 🛠️ Setup Instructions

### Backend Setup

```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
