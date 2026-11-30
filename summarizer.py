import os
import requests
from pypdf import PdfReader
from rich.console import Console
from rich.panel import Panel
from rich.markdown import Markdown

console = Console()

def extract_text(file_path):
    if not os.path.exists(file_path):
        return None
    if file_path.lower().endswith(".pdf"):
        reader = PdfReader(file_path)
        return "\n".join(page.extract_text() or "" for page in reader.pages)
    elif file_path.lower().endswith(".txt"):
        with open(file_path, "r", encoding="utf-8") as f:
            return f.read()
    return "UNSUPPORTED"

def generate_study_notes(content, lang_choice):
    api_key = os.environ.get("GEMINI_API_KEY", "").strip()
    if not api_key:
        console.print("[bold red]❌ Error: GEMINI_API_KEY সেট করা নেই![/bold red]")
        console.print("[yellow]টার্মিনালে লিখুন: export GEMINI_API_KEY='আপনার_কী'[/yellow]")
        return None

    lang_instruction = (
        "Explain in simple academic English with clear bullet points."
        if lang_choice == "1"
        else "Explain in easy Bengali mixed with English technical terms (Banglish/Bangla) so a Bangladeshi university student can understand easily."
    )

    prompt = f"""
    You are an expert university study assistant. Analyze this lecture content and create an exam-focused short note.
    {lang_instruction}

    Use this exact Markdown format:
    ## 📌 Key Concepts & Summary
    ## 📐 Important Formulas / Definitions / Syntax
    ## ❓ Top 5 Expected Exam & Viva Questions (with Short Answers)

    Lecture Content:
    {content[:15000]}
    """

    url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-3-flash-preview:generateContent"
    payload = {"contents": [{"parts": [{"text": prompt}]}]}

    with console.status("[bold green]🧠 AI নোট তৈরি করছে...[/bold green]"):
        try:
            res = requests.post(url, params={"key": api_key}, json=payload, timeout=30)
            data = res.json()
            if res.status_code == 200:
                return data["candidates"][0]["content"]["parts"][0]["text"]
            console.print(f"[bold red]❌ API Error:[/bold red] {data.get('error', {}).get('message', 'Unknown Error')}")
        except Exception as e:
            console.print(f"[bold red]❌ Connection Error:[/bold red] {e}")
    return None

def main():
    console.print(Panel.fit(
        "[bold cyan]📚 Smart Study Note & PDF Summarizer[/bold cyan]\n"
        "[dim]Turn long lecture slides into exam-ready short notes![/dim]",
        border_style="cyan"
    ))

    file_path = console.input("\n[bold yellow]📂 ফাইলের নাম দিন (যেমন: test.txt বা lecture.pdf): [/bold yellow]").strip()
    console.print("\n1. English (Academic)\n2. বাংলা + English (সহজ ব্যাখ্যা)")
    lang = console.input("[bold yellow]ভাষা সিলেক্ট করুন (1 বা 2): [/bold yellow]").strip()

    text = extract_text(file_path)
    if text is None:
        console.print("[bold red]❌ ফাইলটি পাওয়া যায়নি![/bold red]")
        return
    elif text == "UNSUPPORTED":
        console.print("[bold red]❌ শুধুমাত্র .pdf এবং .txt ফাইল চলবে।[/bold red]")
        return
    elif not text.strip():
        console.print("[bold red]❌ ফাইলটি খালি বা স্ক্যান করা ইমেজ PDF।[/bold red]")
        return

    notes = generate_study_notes(text, lang)
    if notes:
        console.print("\n")
        console.print(Panel(Markdown(notes), title="[bold green]✅ Generated Study Note[/bold green]", border_style="green"))
        out_file = "Short_Note_" + os.path.splitext(os.path.basename(file_path))[0] + ".md"
        with open(out_file, "w", encoding="utf-8") as f:
            f.write(notes)
        console.print(f"\n[bold cyan]💾 সেভ হয়েছে:[/bold cyan] [underline]{out_file}[/underline]")

if __name__ == "__main__":
    main()
