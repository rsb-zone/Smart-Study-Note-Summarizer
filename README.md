# 📚 Smart Study Note & PDF Summarizer

A Termux-friendly Python CLI tool that turns lengthy lecture PDFs and text files into structured, exam-ready short notes with key concepts, formulas/syntax, and expected viva questions using Gemini AI.

## ✨ Features
- **PDF & TXT Support:** Extracts text cleanly from university lecture slides and notes.
- **Bilingual Study Guide:** Generates notes in either **Academic English** or **Easy Bangla + English**.
- **Exam-Focused Structure:** Automatically separates Key Concepts, Formulas/Syntax, and Top 5 Expected Viva/Exam Questions.
- **Auto-Save:** Saves the generated summary as a clean Markdown (`.md`) file for quick revision.
- **Easy Setup:** Automatically prompts for your Gemini API Key on the first run and saves it locally.
- **Rich Terminal UI:** Styled panels and formatted Markdown output right in the terminal.

## 🚀 How to Run

### 1. Clone the repository
```bash
git clone https://github.com
cd Smart-Study-Note-Summarizer
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the tool
```bash
python summarizer.py
```
*(Note: On your first run, the tool will ask for your free Google Gemini API Key and save it automatically for future use.)*
