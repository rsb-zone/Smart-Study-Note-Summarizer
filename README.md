# 📚 Smart Study Note & PDF Summarizer

An AI-powered command-line tool built with Python and Google Gemini API that extracts text from PDF or TXT study materials and generates structured, easy-to-read academic summaries—with support for saving the output directly as a clean PDF.

✨ **Termux & Mobile Friendly:** Designed to run smoothly on Android (via Termux) as well as desktop environments.

---

## 🚀 Features

- **PDF & Text Extraction:** Reads study notes directly from `.pdf` and `.txt` files.
- **AI-Powered Summarization:** Uses Google Gemini API to create clear, structured academic notes.
- **Auto API Key Setup:** Prompts for your Gemini API key on first run and saves it locally in a `.env` file for future use.
- **PDF Export with Unicode Support:** Saves generated summaries as formatted PDFs with support for Bengali and English fonts.
- **Clean Terminal UI:** Uses `rich` to display formatted markdown and helpful status prompts in the terminal.

---

## 🛠️ Requirements

Make sure you have Python 3 installed, along with the required libraries:

```bash
pip install pypdf rich fpdf2 requests
```

---

## 💻 How to Use

1. **Clone the repository:**
   ```bash
   git clone https://github.com
   cd Smart-Study-Note-Summarizer
   ```

2. **Run the script:**
   ```bash
   python main.py
   ```

3. **Enter your Gemini API Key:**
   - When prompted for the first time, paste your Google Gemini API key.
   - It will be saved automatically in a `.env` file so you don't have to enter it again.

4. **Follow the on-screen prompts** to select your study file, choose your preferred language, and generate your summarized PDF.

---

## 🔒 Security Note

Never upload your `.env` file containing your personal `GEMINI_API_KEY` to GitHub. Always keep `.env` listed in your `.gitignore` file.
