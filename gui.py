"""
Graphical User Interface for PDF Merger
"""
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from pathlib import Path
import threading
from pdf_merger import merge_pdfs


class PDFMergerGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("PDF Merger")
        self.root.geometry("700x500")
        self.root.resizable(True, True)
        
        self.pdf_files = []
        
        self.setup_ui()
    
    def setup_ui(self):
        # Title
        title_label = tk.Label(
            self.root,
            text="PDF Merger",
            font=("Arial", 20, "bold"),
            pady=10
        )
        title_label.pack()
        
        # File list frame
        list_frame = tk.Frame(self.root)
        list_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        # Listbox with scrollbar
        scrollbar = tk.Scrollbar(list_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.file_listbox = tk.Listbox(
            list_frame,
            yscrollcommand=scrollbar.set,
            selectmode=tk.EXTENDED,
            font=("Arial", 10)
        )
        self.file_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.file_listbox.yview)
        
        # Button frame
        button_frame = tk.Frame(self.root)
        button_frame.pack(pady=10)
        
        # Add files button
        add_button = tk.Button(
            button_frame,
            text="Add PDF Files",
            command=self.add_files,
            width=15,
            bg="#4CAF50",
            fg="white",
            font=("Arial", 10, "bold")
        )
        add_button.grid(row=0, column=0, padx=5)
        
        # Remove selected button
        remove_button = tk.Button(
            button_frame,
            text="Remove Selected",
            command=self.remove_selected,
            width=15,
            bg="#f44336",
            fg="white",
            font=("Arial", 10, "bold")
        )
        remove_button.grid(row=0, column=1, padx=5)
        
        # Clear all button
        clear_button = tk.Button(
            button_frame,
            text="Clear All",
            command=self.clear_all,
            width=15,
            bg="#FF9800",
            fg="white",
            font=("Arial", 10, "bold")
        )
        clear_button.grid(row=0, column=2, padx=5)
        
        # Move up/down buttons
        move_frame = tk.Frame(self.root)
        move_frame.pack(pady=5)
        
        move_up_button = tk.Button(
            move_frame,
            text="Move Up ↑",
            command=self.move_up,
            width=12
        )
        move_up_button.grid(row=0, column=0, padx=5)
        
        move_down_button = tk.Button(
            move_frame,
            text="Move Down ↓",
            command=self.move_down,
            width=12
        )
        move_down_button.grid(row=0, column=1, padx=5)
        
        # Status label
        self.status_label = tk.Label(
            self.root,
            text="No files added yet",
            font=("Arial", 10),
            fg="gray"
        )
        self.status_label.pack(pady=5)
        
        # Merge button
        self.merge_button = tk.Button(
            self.root,
            text="Merge PDFs",
            command=self.merge,
            width=20,
            height=2,
            bg="#2196F3",
            fg="white",
            font=("Arial", 12, "bold")
        )
        self.merge_button.pack(pady=10)
    
    def add_files(self):
        files = filedialog.askopenfilenames(
            title="Select PDF files to merge",
            filetypes=[("PDF files", "*.pdf"), ("All files", "*.*")]
        )
        
        for file in files:
            if file not in self.pdf_files:
                self.pdf_files.append(file)
                self.file_listbox.insert(tk.END, Path(file).name)
        
        self.update_status()
    
    def remove_selected(self):
        selected = self.file_listbox.curselection()
        if not selected:
            messagebox.showwarning("Warning", "Please select files to remove")
            return
        
        # Remove in reverse order to maintain indices
        for index in reversed(selected):
            self.file_listbox.delete(index)
            del self.pdf_files[index]
        
        self.update_status()
    
    def clear_all(self):
        if self.pdf_files:
            if messagebox.askyesno("Confirm", "Remove all files from the list?"):
                self.pdf_files.clear()
                self.file_listbox.delete(0, tk.END)
                self.update_status()
    
    def move_up(self):
        selected = self.file_listbox.curselection()
        if not selected or selected[0] == 0:
            return
        
        index = selected[0]
        # Swap in list
        self.pdf_files[index], self.pdf_files[index - 1] = \
            self.pdf_files[index - 1], self.pdf_files[index]
        
        # Update listbox
        self.refresh_listbox()
        self.file_listbox.selection_set(index - 1)
    
    def move_down(self):
        selected = self.file_listbox.curselection()
        if not selected or selected[0] >= len(self.pdf_files) - 1:
            return
        
        index = selected[0]
        # Swap in list
        self.pdf_files[index], self.pdf_files[index + 1] = \
            self.pdf_files[index + 1], self.pdf_files[index]
        
        # Update listbox
        self.refresh_listbox()
        self.file_listbox.selection_set(index + 1)
    
    def refresh_listbox(self):
        self.file_listbox.delete(0, tk.END)
        for file in self.pdf_files:
            self.file_listbox.insert(tk.END, Path(file).name)
    
    def update_status(self):
        count = len(self.pdf_files)
        if count == 0:
            self.status_label.config(text="No files added yet", fg="gray")
        elif count == 1:
            self.status_label.config(text="1 file ready to merge", fg="blue")
        else:
            self.status_label.config(text=f"{count} files ready to merge", fg="blue")
    
    def merge(self):
        if len(self.pdf_files) < 2:
            messagebox.showwarning(
                "Warning",
                "Please add at least 2 PDF files to merge"
            )
            return
        
        output_file = filedialog.asksaveasfilename(
            title="Save merged PDF as",
            defaultextension=".pdf",
            filetypes=[("PDF files", "*.pdf"), ("All files", "*.*")]
        )
        
        if not output_file:
            return
        
        # Disable merge button during operation
        self.merge_button.config(state=tk.DISABLED, text="Merging...")
        
        # Run merge in separate thread to keep GUI responsive
        def merge_thread():
            try:
                success = merge_pdfs(self.pdf_files, output_file)
                
                if success:
                    self.root.after(0, lambda: messagebox.showinfo(
                        "Success",
                        f"PDFs merged successfully!\n\nOutput: {Path(output_file).name}"
                    ))
                else:
                    self.root.after(0, lambda: messagebox.showerror(
                        "Error",
                        "Failed to merge PDFs. Check console for details."
                    ))
            finally:
                self.root.after(0, lambda: self.merge_button.config(
                    state=tk.NORMAL,
                    text="Merge PDFs"
                ))
        
        threading.Thread(target=merge_thread, daemon=True).start()


def main():
    root = tk.Tk()
    app = PDFMergerGUI(root)
    root.mainloop()


if __name__ == '__main__':
    main()
