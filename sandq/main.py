import sys
import chainlit as cl
import os
import tempfile # Import the tempfile module

from agents.pdf_summarizer import PDFSummarizer
from agents.quiz_generator import QuizGenerator

# Initialize agents
summarizer = PDFSummarizer()
quiz_gen = QuizGenerator()

@cl.on_chat_start
async def start():
    # Prompt user to upload a PDF file
    files = None
    while files is None:
        files = await cl.AskFileMessage(
            content="Please upload a PDF file to summarize and generate a quiz from!",
            accept=["application/pdf"],
            max_size_mb=10,
            timeout=180,
        ).send()

    pdf_file = files[0]
    await cl.Message(f"Processing PDF: {pdf_file.name}").send()

    # Use NamedTemporaryFile to safely handle temporary PDF storage
    temp_file = tempfile.NamedTemporaryFile(delete=False, suffix=".pdf")
    temp_file.write(pdf_file.content)
    temp_file.close()
    temp_pdf_path = temp_file.name

    try:
        # 1. Summarize PDF
        summary = summarizer.summarize_pdf(temp_pdf_path)
        await cl.Message(content="--- PDF Summary ---").send()
        await cl.Message(content=summary).send()

        # 2. Extract content for quiz generation (using the full text)
        full_text_for_quiz = ""
        try:
            from pypdf import PdfReader
            reader = PdfReader(temp_pdf_path)
            for page in reader.pages:
                full_text_for_quiz += page.extract_text() or ""
        except Exception as e:
            await cl.Message(content=f"An error occurred during text extraction for quiz generation: {e}").send()
            full_text_for_quiz = ""

        if full_text_for_quiz:
            # 3. Generate Quiz
            quiz = quiz_gen.generate_quiz(full_text_for_quiz, quiz_type="mcq")
            await cl.Message(content="--- Generated Quiz (MCQ) ---").send()
            if "error" in quiz:
                await cl.Message(content=quiz["error"]).send()
            else:
                for i, q in enumerate(quiz["quiz"]):
                    msg = cl.Message(content=f"Q{i+1}: {q['question']}")
                    await msg.send()
                    if q['type'] == 'mcq':
                        options_str = ""
                        for j, option in enumerate(q['options']):
                            options_str += f"  {chr(65+j)}. {option}\n"
                        await cl.Message(content=options_str).send()
                        await cl.Message(content=f"  Correct Answer: {q['correct_answer']}").send()
                    elif q['type'] == 'open_ended':
                        await cl.Message(content=f"  Answer: {q['answer']}").send()
        else:
            await cl.Message(content="--- Quiz Generation Skipped ---").send()
            await cl.Message(content="Could not extract text from PDF to generate quiz.").send()

    except Exception as e:
        await cl.Message(content=f"An unexpected error occurred: {e}").send()
    finally:
        # Clean up the temporary file
        os.remove(temp_pdf_path)

# Ensure the current directory is in sys.path for module imports
if '.' not in sys.path:
    sys.path.append('.')

# Chainlit will handle the execution of the @cl.on_chat_start function
# when `chainlit run main.py` is executed.
# No need for the `if __name__ == "__main__": main()` block anymore.