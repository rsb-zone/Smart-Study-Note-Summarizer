import os
import requests
from pypdf import PdfReader
from rich.console import Console
from rich.panel import Panel
from rich.markdown import Markdown
from fpdf import FPDF

console = Console()

def get_api_key():
    env_file = ".env"
    if os.path.exists(env_file):
        with open(env_file, "r") as f:
            for line in f:
                if line.startswith("GEMINI_API_KEY="):
                    saved_key = line.strip().split("=", 1)[1]
                    if saved_key:
                        return saved_key

    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key and api_key != "your_api_key_here":
        return api_key

    console.print("\n[bold yellow]🔑 প্রথমবার ব্যবহারের জন্য আপনার Google Gemini API Key দিন:[/bold yellow]")
    api_key = input("👉 API Key পেস্ট করুন: ").strip()
    with open(env_file, "w") as f:
        f.write(f"GEMINI_API_KEY={api_key}\n")
    console.print("[bold green]✅ API Key সফলভাবে সেভ হয়েছে! পরের বার আর চাইবে না।[/bold green]\n")
    return api_key

def extract_text(file_path):
    if file_path.lower().endswith(".pdf"):
        reader = PdfReader(file_path)
        text = ""
        for page in reader.pages:
            extracted = page.extract_text()
            if extracted:
                text += extracted + "\n"
        return text
    else:
        with open(file_path, "r", encoding="utf-8") as f:
            return f.read()

def save_as_pdf(text_content, output_pdf_path):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_auto_page_break(auto=True, margin=15)
    
    # Termux/System-এ বাংলা বা ইউনিকোড ফন্ট থাকলে তা ব্যবহারের চেষ্টা করবে
    font_paths = [
        "/system/fonts/NotoSansBengali-Regular.ttf",
        "/system/fonts/DroidSans.ttf",
        "/data/data/com.termux/files/usr/share/fonts/TTF/DejaVuSans.ttf"
    ]
    font_loaded = False
    for path in font_paths:
        if os.path.exists(path):
            pdf.add_font("CustomFont", "", path, uni=True)
            pdf.set_font("CustomFont", size=11)
            font_loaded = True
            break

    if not font_loaded:
        pdf.set_font("Helvetica", size=11)
        text_content = text_content.encode("latin-1", "replace").decode("latin-1")

    clean_text = text_content.replace("**", "").replace("## ", "").replace("### ", "")
    for line in clean_text.split("\n"):
        pdf.multi_cell(0, 7, line)
    pdf.output(output_pdf_path)

def summarize_notes(text, lang_choice, api_key):
    lang_instruction = (
        "Write the entire study note in clear, formal Academic English."
        if lang_choice == "1"
        else "Write the study note in easy-to-understand Bangla mixed with key English technical terms (Bangla + English)."
    )

    prompt = f"""
You are an expert university tutor. Turn the following lecture content into an exam-ready short note.
{lang_instruction}

IMPORTANT FORMATTING RULES:
- DO NOT use raw LaTeX symbols like $ or \\rightarrow or \\text. Use clean Unicode characters instead (e.g., CO₂, H₂O, →).
- Structure the note strictly with these three headings:
  ## 📌 Key Concepts & Summary
  ## 📐 Important Formulas / Definitions / Syntax
  ## 🎯 Top 5 Expected Exam & Viva Questions (with Short Answers)

Lecture Content:
{text[:15000]}
"""

    url = f"https://googleapis.com{api_key}"
    headers = {"Content-Type": "application/json"}
    payload = {"contents": [{"parts": [{"text": prompt}]}]}

    response = requests.post(url, headers=headers, json=payload)
    if response.status_code == 200:
        data = response.json()
        return data["candidates"][0]["content"]["parts"][0]["text"]
    else:
        raise Exception(f"API Error {response.status_code}: {response.text}")

def main():
    console.print(Panel.fit(
        "[bold cyan]📚 Smart Study Note & PDF Summarizer[/bold cyan]\n[white]Turn long lecture slides into exam-ready short notes![/white]",
        border_style="cyan"
    ))

    api_key = get_api_key()

    file_path = input("\n📂 ফাইলের নাম দিন (যেমন: test.txt বা lecture.pdf): ").strip()
    if not os.path.exists(file_path):
        console.print("[bold red]❌ ফাইলটি পাওয়া যায়নি! সঠিক নাম দিন।[/bold red]")
        return

    console.print("\n1. English (Academic)")
    console.print("2. বাংলা + English (সহজ ভাষায়)")
    lang_choice = input("ভাষা সিলেক্ট করুন (1 বা 2): ").strip()

    with console.status("[bold green]⏳ নোট তৈরি হচ্ছে, অপেক্ষা করুন...[/bold green]"):
        try:
            content = extract_text(file_path)
            summary = summarize_notes(content, lang_choice, api_key)
        except Exception as e:
            console.print(f"[bold red]❌ সমস্যা হয়েছে: {e}[/bold red]")
            return

    console.print("\n")
    console.print(Panel(Markdown(summary), title="✅ Generated Study Note", border_style="green"))

    base_name = os.path.splitext(os.path.basename(file_path))[0]
    md_file = f"Short_Note_{base_name}.md"
    pdf_file = f"Short_Note_{base_name}.pdf"

    with open(md_file, "w", encoding="utf-8") as f:
        f.write(summary)

    try:
        save_as_pdf(summary, pdf_file)
        console.print(f"\n[bold green]💾 নোট সেভ হয়েছে:[/bold green] [cyan]{md_file}[/cyan] এবং [cyan]{pdf_file}[/cyan]")
    except Exception:
        console.print(f"\n[bold green]💾 Markdown নোট সেভ হয়েছে:[/bold green] [cyan]{md_file}[/cyan]")

if __name__ == "__main__":
    main()
    
