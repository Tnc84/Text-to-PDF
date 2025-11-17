import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.units import inch
import os
import re


class TextToPDFConverter:
    def __init__(self, root):
        self.root = root
        self.root.title("Text to PDF Converter")
        self.root.geometry("900x700")
        self.root.resizable(True, True)
        
        self.selected_file = None
        self.text_content = ""
        self.font_size = 10
        self.font_family = 'Courier'
        
        # Create GUI components
        self.create_widgets()
    
    def create_widgets(self):
        # Top frame for file operations
        top_frame = tk.Frame(self.root)
        top_frame.pack(fill=tk.X, padx=10, pady=5)
        
        # File selection button
        self.select_button = tk.Button(
            top_frame,
            text="Load Text File",
            command=self.select_file,
            width=15
        )
        self.select_button.pack(side=tk.LEFT, padx=5)
        
        # Format options frame
        format_frame = tk.Frame(top_frame)
        format_frame.pack(side=tk.LEFT, padx=10)
        
        # Font size label and dropdown
        tk.Label(format_frame, text="Font Size:").pack(side=tk.LEFT, padx=2)
        self.font_size_var = tk.StringVar(value="10")
        font_size_combo = ttk.Combobox(format_frame, textvariable=self.font_size_var, 
                                       values=["8", "9", "10", "11", "12", "14", "16", "18", "20"],
                                       width=5, state="readonly")
        font_size_combo.pack(side=tk.LEFT, padx=2)
        font_size_combo.bind("<<ComboboxSelected>>", self.update_font_size)
        
        # Font family label and dropdown
        tk.Label(format_frame, text="Font:").pack(side=tk.LEFT, padx=2)
        self.font_family_var = tk.StringVar(value="Courier")
        font_family_combo = ttk.Combobox(format_frame, textvariable=self.font_family_var,
                                         values=["Courier", "Helvetica", "Times-Roman"],
                                         width=12, state="readonly")
        font_family_combo.pack(side=tk.LEFT, padx=2)
        font_family_combo.bind("<<ComboboxSelected>>", self.update_font_family)
        
        # Convert button
        self.convert_button = tk.Button(
            top_frame,
            text="Convert to PDF",
            command=self.convert_to_pdf,
            width=15,
            bg="#4CAF50",
            fg="white"
        )
        self.convert_button.pack(side=tk.RIGHT, padx=5)
        
        # Editor frame with text widget and buttons
        editor_frame = tk.Frame(self.root)
        editor_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        # Left panel for row operations
        left_panel = tk.Frame(editor_frame, width=150)
        left_panel.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 5))
        left_panel.pack_propagate(False)
        
        # Row operation buttons
        tk.Label(left_panel, text="Row Operations", font=("Arial", 10, "bold")).pack(pady=5)
        
        self.add_row_button = tk.Button(
            left_panel,
            text="Add Row",
            command=self.add_row,
            width=12
        )
        self.add_row_button.pack(pady=5)
        
        self.delete_row_button = tk.Button(
            left_panel,
            text="Delete Row",
            command=self.delete_row,
            width=12
        )
        self.delete_row_button.pack(pady=5)
        
        # Text editor frame
        text_frame = tk.Frame(editor_frame)
        text_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        # Text editor with scrollbar
        scrollbar = tk.Scrollbar(text_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.text_editor = tk.Text(
            text_frame,
            wrap=tk.WORD,
            yscrollcommand=scrollbar.set,
            font=("Courier", 10)
        )
        self.text_editor.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.text_editor.yview)
        
        # Status label
        self.status_label = tk.Label(
            self.root,
            text="Ready",
            fg="green",
            anchor=tk.W
        )
        self.status_label.pack(fill=tk.X, padx=10, pady=5)
    
    def update_font_size(self, event=None):
        """Update font size from dropdown"""
        try:
            self.font_size = int(self.font_size_var.get())
        except ValueError:
            self.font_size = 10
    
    def update_font_family(self, event=None):
        """Update font family from dropdown"""
        self.font_family = self.font_family_var.get()
    
    def add_row(self):
        """Add a new empty row at the cursor position"""
        cursor_pos = self.text_editor.index(tk.INSERT)
        line_num = int(cursor_pos.split('.')[0])
        self.text_editor.insert(f"{line_num}.0", "\n")
        self.text_editor.mark_set(tk.INSERT, f"{line_num + 1}.0")
        self.text_editor.focus()
    
    def delete_row(self):
        """Delete the current row"""
        cursor_pos = self.text_editor.index(tk.INSERT)
        line_num = int(cursor_pos.split('.')[0])
        
        # Get the line content
        line_start = f"{line_num}.0"
        line_end = f"{line_num}.end"
        line_content = self.text_editor.get(line_start, line_end)
        
        # Delete the line
        if line_num > 1:
            # Delete from end of previous line to start of next line
            self.text_editor.delete(f"{line_num - 1}.end", f"{line_num + 1}.0")
            # Set cursor to end of previous line
            self.text_editor.mark_set(tk.INSERT, f"{line_num - 1}.end")
        else:
            # First line - delete to start of next line
            if int(self.text_editor.index('end-1c').split('.')[0]) > 1:
                self.text_editor.delete(line_start, f"{line_num + 1}.0")
            else:
                # Only one line, just clear it
                self.text_editor.delete(line_start, line_end)
        
        self.text_editor.focus()
    
    def select_file(self):
        """Open file dialog to select a text file"""
        file_path = filedialog.askopenfilename(
            title="Select a Text File",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
        )
        
        if file_path:
            self.selected_file = file_path
            try:
                # Read the text file
                with open(file_path, 'r', encoding='utf-8') as file:
                    text_content = file.read()
                
                # Clean markdown-specific formatting
                text_content = self.clean_markdown_formatting(text_content)
                
                # Display in text editor
                self.text_editor.delete(1.0, tk.END)
                self.text_editor.insert(1.0, text_content)
                self.text_content = text_content
                
                # Update status
                file_name = os.path.basename(file_path)
                self.status_label.config(text=f"Loaded: {file_name}", fg="green")
                self.convert_button.config(state=tk.NORMAL)
                
            except Exception as e:
                messagebox.showerror("Error", f"Failed to load file: {str(e)}")
                self.status_label.config(text="Failed to load file", fg="red")
    
    def clean_markdown_formatting(self, text):
        """Remove markdown-specific formatting from text"""
        lines = text.split('\n')
        cleaned_lines = []
        
        for line in lines:
            stripped = line.strip()
            
            # Skip lines that are mostly slashes (like ///////////////////////////////////////////////////////////##)
            if stripped.count('/') > 5:
                # If line is mostly slashes and possibly followed by ##, skip it
                test_line = stripped.replace('/', '').replace('#', '').replace(' ', '').replace('-', '')
                if len(test_line) == 0 or len(test_line) < len(stripped) * 0.2:
                    continue
            
            # Skip markdown table delimiters (lines with | characters that look like table rows/separators)
            if '|' in stripped:
                # Check if it's a table delimiter pattern (like |---|---| or |   |   |)
                # Count pipe characters - if there are multiple pipes, it's likely a table delimiter
                pipe_count = stripped.count('|')
                if pipe_count >= 2:
                    # Remove all pipes, spaces, dashes, and colons to check if line is mostly formatting
                    # (table delimiters typically only contain |, spaces, -, and :)
                    test_line = stripped.replace('|', '').replace(' ', '').replace('-', '').replace(':', '')
                    # If after removing those characters there's little or no content, it's a delimiter
                    if len(test_line) == 0 or (len(test_line) < len(stripped) * 0.3):
                        # Skip this line
                        continue
            
            # Remove markdown header markers (#, ##, ###) from anywhere in the line
            line = re.sub(r'#+', '', line)
            
            # Remove markdown bold markers (**) from anywhere in the line
            line = line.replace('**', '')
            
            # Remove markdown underline markers (==) from anywhere in the line
            line = line.replace('==', '')
            
            # Remove bullet points (•) from anywhere in the line
            line = line.replace('•', '')
            
            # Remove standalone dashes at the beginning of lines (markdown list items)
            line = re.sub(r'^-\s+', '', line)
            
            # Remove combinations like **# or == **
            line = re.sub(r'\*+\#+', '', line)
            line = re.sub(r'==\s*\*+', '', line)
            line = re.sub(r'\*+\s*==', '', line)
            
            cleaned_lines.append(line)
        
        # Normalize empty lines - collapse multiple consecutive empty lines into one
        normalized_lines = []
        prev_empty = False
        for line in cleaned_lines:
            is_empty = not line.strip()
            if is_empty:
                # Only add empty line if previous line was not empty
                if not prev_empty:
                    normalized_lines.append('')
                prev_empty = True
            else:
                normalized_lines.append(line)
                prev_empty = False
        
        return '\n'.join(normalized_lines)
    
    def convert_to_pdf(self):
        """Convert the text from editor to PDF"""
        # Get text from editor
        text_content = self.text_editor.get(1.0, tk.END)
        
        if not text_content.strip():
            messagebox.showerror("Error", "Text editor is empty. Please load a file or add some text.")
            return
        
        # Clean markdown-specific formatting
        text_content = self.clean_markdown_formatting(text_content)
        
        try:
            # Determine output path
            if self.selected_file:
                pdf_path = os.path.splitext(self.selected_file)[0] + ".pdf"
            else:
                # Save dialog if no file was loaded
                pdf_path = filedialog.asksaveasfilename(
                    title="Save PDF As",
                    defaultextension=".pdf",
                    filetypes=[("PDF files", "*.pdf"), ("All files", "*.*")]
                )
                if not pdf_path:
                    return
            
            # Create PDF document with extra bottom margin for page numbers
            doc = SimpleDocTemplate(
                pdf_path,
                pagesize=A4,
                rightMargin=0.75*inch,
                leftMargin=0.75*inch,
                topMargin=0.75*inch,
                bottomMargin=1.0*inch  # Increased bottom margin for page numbers
            )
            
            # Function to add page numbers
            def add_page_number(canvas_obj, doc):
                page_num = canvas_obj.getPageNumber()
                canvas_obj.saveState()
                canvas_obj.setFont("Helvetica", 9)
                # Center the page number at the bottom of the page
                canvas_obj.drawCentredString(
                    A4[0] / 2.0,
                    0.4 * inch,
                    str(page_num)
                )
                canvas_obj.restoreState()
            
            # Set page numbering callbacks
            doc.onFirstPage = add_page_number
            doc.onLaterPages = add_page_number
            
            # Prepare content
            story = []
            styles = getSampleStyleSheet()
            
            # Use selected font style
            style = styles['Normal']
            style.fontName = self.font_family
            style.fontSize = self.font_size
            
            # Split text into lines and add to PDF
            lines = text_content.split('\n')
            prev_was_empty = False
            
            for line in lines:
                # Replace special characters that might cause issues
                line = line.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
                
                if line.strip():
                    # Non-empty line - add as paragraph
                    story.append(Paragraph(line, style))
                    prev_was_empty = False
                else:
                    # Empty line - only add spacing if previous line was not empty
                    # This ensures exactly one line spacing between paragraphs
                    if not prev_was_empty:
                        story.append(Spacer(1, 12))
                    prev_was_empty = True
            
            # Build PDF
            doc.build(story)
            
            # Show success message
            self.status_label.config(
                text=f"PDF created successfully: {os.path.basename(pdf_path)}",
                fg="green"
            )
            messagebox.showinfo(
                "Success",
                f"PDF created successfully!\n\nSaved as: {pdf_path}"
            )
            
        except FileNotFoundError:
            messagebox.showerror("Error", "The selected file could not be found.")
        except PermissionError:
            messagebox.showerror("Error", "Permission denied. Please check file permissions.")
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred: {str(e)}")
            self.status_label.config(text="Conversion failed", fg="red")


def main():
    root = tk.Tk()
    app = TextToPDFConverter(root)
    root.mainloop()


if __name__ == "__main__":
    main()

