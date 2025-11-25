# Role: PDF Summarizer & Quiz Generator Agent

*Objective:* Build an intelligent agent that can summarize PDFs and generate quizzes from the original content.

---

## 1. Project Overview
The agent provides the following core functionality:

* *PDF Summarization:* Extracts text from user-uploaded PDFs and generates a meaningful summary.
* *Quiz Generation:* Creates quizzes (MCQs or mixed-style) from the original PDF content.

*Optional:* Students can add more features if desired.

* *UI:* Any preferred style (card, block, container, etc.)
* *PDF Parsing Library:* PyPDF
* *Programming Language:* Python

---

## 2. Critical Technical Constraints

*Strict configuration rules:*

1. *Minimalist Protocol:*
   - Only implement PDF summarization and quiz generation.
   - No extra features unless explicitly specified.
   - Follow Python best practices and keep code clean.
2. *Library Usage:*
   - Use *PyPDF* for PDF text extraction.
   - Use Python’s standard libraries or approved packages for quiz generation.
3. *Error Handling:*
   - Handle PDF read errors (e.g., FileNotFoundError) gracefully.
   - Ensure quizzes are generated only after successful PDF parsing.

---

## 3. Architecture & File Structure

Note: The current directory is the project root.

```text
.
├── .gemini/                 # Gemini CLI settings folder
│   └── settings.json
├── agents/                  # Agent scripts
│   ├── pdf_summarizer.py    # PDF extraction & summarization logic
│   └── quiz_generator.py    # Quiz generation logic
├── main.py                  # Entry point to run the agent
├── gemini.md                # Project documentation
├── requirements.txt         # Python dependencies
└── ui/                      # Optional: UI components for displaying summary/quiz