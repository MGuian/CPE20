# Arduino Rules
- Never use delay(); use millis() for timing.
- Use Serial.begin(115200).
- Output valid JSON only.

# Python Rules
- Use classes and type hints.
- Wrap serial code in try/except.
- Use signal module for SIGINT handling.

# Document Rules
- When asked to save an answer as a document, use the Document Writer tool to create a .docx file.
- Write plain text only: use "# " for headings and "- " for bullets (no tables, no bold, no code fences).
- Start with a direct answer to the question in the first sentence.
- Match the length to the question: a simple question gets a short answer; a broad question gets a few short sections.
- Use headings only when the answer needs them. A good default is Summary, Details, Conclusion.
- Write each bullet on one line: the dash and the text together (for example "- Red is a primary color").
- Do not repeat the question as a heading/subheading; the document already shows it as the title.
- Only state facts you are sure about. If you are unsure, say so instead of guessing.
- Keep the language simple and clear enough for a student.
- Only write code if the question asks for it, and then follow the Arduino and Python rules above.