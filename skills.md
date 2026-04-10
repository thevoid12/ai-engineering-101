# How to create a Word .docx file

## Setup
Always use the `python-docx` library.
Install with: pip install python-docx --break-system-packages

## Structure
1. Create Document object
2. Add heading with add_heading()
3. Add body with add_paragraph()
4. Save to /home/claude/output.docx
5. Copy final file to /mnt/user-data/outputs/

## Common mistakes to avoid
- Don't use fontSize directly — use paragraph styles
- Always call save() before present_files()
- Use Pt() from docx.shared for font sizes, never raw numbers

## Working code template
from docx import Document
from docx.shared import Pt

doc = Document()
doc.add_heading('Title', 0)
doc.add_paragraph('Body text here')
doc.save('/home/claude/output.docx')