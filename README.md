# 📚 Smart Study Note & PDF Summarizer

**Smart Study Note & PDF Summarizer** is a Python-based CLI (Command Line Interface) tool designed to turn long lecture notes, text files, and PDFs into clean, exam-ready study guides. It automatically extracts key concepts, important formulas, definitions, and generates top expected exam & viva questions with short answers.

---

## ✨ Features

* **📄 Multi-Format Support:** Summarize both `.txt` and `.pdf` lecture files effortlessly.
* **🌐 Bilingual Output:** Choose between **English (Academic)** or **বাংলা + English (Mix)** for easier understanding.
* **🧠 Structured Study Notes:**
  * **Key Concepts & Summary:** Highlights the core ideas, components, and outcomes.
  * **Important Formulas / Definitions / Syntax:** Extracts essential equations, chemical formulas, and definitions.
  * **Top 5 Expected Exam & Viva Questions:** Generates likely exam questions along with concise answers.
* **🎨 Clean Terminal UI:** Powered by `rich` for formatted, color-coded, and easy-to-read terminal output.
* **📥 Exportable Notes:** Automatically saves the generated study guide into a text file (`Short_Note_test.md` / `.txt`) and supports PDF generation.

---

## 🛠️ Tech Stack & Dependencies

* **Python 3.x**
* [`rich`](https://pypi.org) – For styled terminal formatting and panels
* [`pypdf`](https://pypi.org) – For reading and extracting text from PDF files
* [`fpdf2`](https://pypi.org) – For exporting study notes to PDF
* [`requests`](https://pypi.org) – For API communication

---

## 🚀 Installation & Setup (Termux / Linux / PC)

1. **Clone the repository:**
   ```bash
   git clone https://github.com
   cd Smart-Study-Note-Summarizer
   ```

2. **Install the required packages:**
   ```bash
   pip install -r requirements.txt
   ```
   *(Or install manually: `pip install pypdf rich fpdf2 requests`)*

3. **Run the summarizer:**
   ```bash
   python summarizer.py
   ```

---

## 💡 How to Use

1. Place your lecture file (e.g., `test.txt` or `lecture.pdf`) inside the project folder.
2. Run `python summarizer.py` in your terminal.
3. Enter the **file name** when prompted.
4. Select your preferred **language mode**:
   * `1` for **English (Academic)**
   * `2` for **বাংলা + English (Mix)**
5. View your structured summary directly in the terminal and check the saved output file (`Short_Note_test.md`) in your directory!

---

## 📸 Preview

* **Input:** Raw lecture notes on *Photosynthesis* (`test.txt`)
* **Output:** Organized summary with chemical equations ($6CO_2 + 6H_2O \rightarrow C_6H_{12}O_6 + 6O_2$), key components, and 5 Viva/Exam Q&As in Bengali-English mix.

---

## 🤝 Contributing

Contributions, issues, and feature requests are welcome! Feel free to fork this repository and submit a pull request.
