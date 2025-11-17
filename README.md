# Text to PDF Converter

A GUI application that converts text files (.txt) to PDF format with an integrated text editor, allowing you to edit content and customize formatting before conversion.

## Features

- **Text Editor Interface** - Full-featured text editor with scrollbar for viewing and editing content
- **Row Operations** - Add or delete rows directly in the editor
- **Customizable Formatting**:
  - Font size selection (8, 9, 10, 11, 12, 14, 16, 18, 20)
  - Font family selection (Courier, Helvetica, Times-Roman)
- **Automatic Markdown Cleaning** - Removes markdown formatting characters:
  - Table delimiters (`|`, `|---|---|`)
  - Header markers (`#`, `##`, `###`)
  - Bold markers (`**`)
  - Underline markers (`==`)
  - Bullet points (`•`)
  - List markers (`-`)
  - Decorative lines (multiple slashes)
- **Smart Paragraph Spacing** - Normalizes multiple empty lines to exactly one line between paragraphs
- **Page Numbering** - Automatically numbers pages starting from 1
- **File Management** - Load text files and save PDFs with ease

## Requirements

- Python 3.6 or higher
- tkinter (usually included with Python)
- reportlab library

## Installation

1. Clone or download this repository

2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

1. Run the application:
   ```bash
   python main.py
   ```

2. **Load a Text File**:
   - Click the "Load Text File" button
   - Select a .txt file from your computer
   - The file content will be loaded into the text editor with markdown formatting automatically cleaned

3. **Edit Content** (optional):
   - Edit text directly in the editor
   - Use "Add Row" button to insert a new empty line at the cursor position
   - Use "Delete Row" button to remove the current line where the cursor is located
   - Make any other text modifications as needed

4. **Customize Formatting** (optional):
   - Select font size from the dropdown (default: 10)
   - Select font family from the dropdown (default: Courier)

5. **Convert to PDF**:
   - Click the "Convert to PDF" button
   - If a file was loaded, the PDF will be saved in the same directory with a .pdf extension
   - If no file was loaded, you'll be prompted to choose a save location

## How It Works

- The application uses tkinter for the GUI interface with a resizable window (900x700)
- reportlab library is used for PDF generation
- Text content is converted with:
  - A4 page size
  - Standard margins (0.75 inches on all sides, 1.0 inch bottom for page numbers)
  - Customizable font size and family
  - Preserved line breaks from the original text
  - Exactly one line spacing between paragraphs
  - Page numbers centered at the bottom of each page

## Markdown Formatting Removal

The application automatically removes common markdown formatting elements:
- Table delimiters and separators
- Header markers (`#`, `##`, `###`)
- Bold and underline markers (`**`, `==`)
- Bullet points and list markers
- Decorative separator lines
- Multiple consecutive empty lines are normalized to single line breaks

## Error Handling

The application handles common errors such as:
- File not found
- Permission errors
- Invalid file formats
- Empty text editor
- Other conversion errors

Error messages are displayed in user-friendly dialog boxes.
