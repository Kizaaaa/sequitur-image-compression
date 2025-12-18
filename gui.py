import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from PIL import Image, ImageTk
import os
import sys
from main import compress_image, decompress_image, get_file_size


class SequiturGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Sequitur Image Compression")
        self.root.geometry("1000x700")
        self.root.resizable(True, True)
        
        # Variables
        self.input_file = tk.StringVar()
        self.output_file = tk.StringVar()
        self.compress_preview_image = None
        self.decompress_preview_image = None
        
        # Create notebook for tabs
        self.notebook = ttk.Notebook(root)
        self.notebook.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Create tabs
        self.compress_frame = ttk.Frame(self.notebook)
        self.decompress_frame = ttk.Frame(self.notebook)
        
        self.notebook.add(self.compress_frame, text='Compress')
        self.notebook.add(self.decompress_frame, text='Decompress')
        
        # Build compress tab
        self.build_compress_tab()
        
        # Build decompress tab
        self.build_decompress_tab()
    
    def build_compress_tab(self):
        # Title
        title = tk.Label(self.compress_frame, text="Compress Image with Sequitur", 
                        font=('Arial', 16, 'bold'))
        title.pack(pady=10)
        
        # Main container with 2 columns
        main_container = tk.Frame(self.compress_frame)
        main_container.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Left column - Controls
        left_column = tk.Frame(main_container)
        left_column.pack(side='left', fill='both', expand=True, padx=(10, 5))
        
        # Right column - Preview
        right_column = tk.Frame(main_container)
        right_column.pack(side='right', fill='both', expand=True, padx=(5, 10))
        
        # === LEFT COLUMN ===
        # Input file section
        input_frame = ttk.LabelFrame(left_column, text="Input Image", padding=10)
        input_frame.pack(fill='x', pady=10)
        
        tk.Label(input_frame, text="Select image to compress:").pack(anchor='w')
        
        input_row = tk.Frame(input_frame)
        input_row.pack(fill='x', pady=5)
        
        self.compress_input_entry = tk.Entry(input_row, textvariable=self.input_file, width=40)
        self.compress_input_entry.pack(side='left', padx=5, fill='x', expand=True)
        
        tk.Button(input_row, text="Browse", command=self.browse_compress_input).pack(side='left')
        
        # Output file section
        output_frame = ttk.LabelFrame(left_column, text="Output File", padding=10)
        output_frame.pack(fill='x', pady=10)
        
        tk.Label(output_frame, text="Save compressed file as:").pack(anchor='w')
        
        output_row = tk.Frame(output_frame)
        output_row.pack(fill='x', pady=5)
        
        self.compress_output_entry = tk.Entry(output_row, textvariable=self.output_file, width=40)
        self.compress_output_entry.pack(side='left', padx=5, fill='x', expand=True)
        
        tk.Button(output_row, text="Browse", command=self.browse_compress_output).pack(side='left')
        
        # Compress button
        tk.Button(left_column, text="COMPRESS", command=self.compress, 
                 font=('Arial', 12, 'bold'), bg='#4CAF50', fg='white',
                 padx=20, pady=10).pack(pady=20)
        
        # Results section
        results_frame = ttk.LabelFrame(left_column, text="Compression Results", padding=10)
        results_frame.pack(fill='both', expand=True, pady=10)
        
        self.compress_results = tk.Text(results_frame, height=10, font=('Courier', 9))
        self.compress_results.pack(fill='both', expand=True)
        self.compress_results.config(state='disabled')
        
        # === RIGHT COLUMN ===
        # Image preview
        preview_frame = ttk.LabelFrame(right_column, text="Image Preview", padding=10)
        preview_frame.pack(fill='both', expand=True)
        
        self.compress_preview_label = tk.Label(preview_frame, text="No image selected", 
                                               bg='lightgray', relief='sunken', borderwidth=2)
        self.compress_preview_label.pack(fill='both', expand=True)
    
    def build_decompress_tab(self):
        # Title
        title = tk.Label(self.decompress_frame, text="Decompress Sequitur File", 
                        font=('Arial', 16, 'bold'))
        title.pack(pady=10)
        
        # Main container with 2 columns
        main_container = tk.Frame(self.decompress_frame)
        main_container.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Left column - Controls
        left_column = tk.Frame(main_container)
        left_column.pack(side='left', fill='both', expand=True, padx=(10, 5))
        
        # Right column - Preview
        right_column = tk.Frame(main_container)
        right_column.pack(side='right', fill='both', expand=True, padx=(5, 10))
        
        # === LEFT COLUMN ===
        # Input file section
        input_frame = ttk.LabelFrame(left_column, text="Compressed File", padding=10)
        input_frame.pack(fill='x', pady=10)
        
        tk.Label(input_frame, text="Select compressed file (.seq):").pack(anchor='w')
        
        input_row = tk.Frame(input_frame)
        input_row.pack(fill='x', pady=5)
        
        self.decompress_input_var = tk.StringVar()
        self.decompress_input_entry = tk.Entry(input_row, textvariable=self.decompress_input_var, width=40)
        self.decompress_input_entry.pack(side='left', padx=5, fill='x', expand=True)
        
        tk.Button(input_row, text="Browse", command=self.browse_decompress_input).pack(side='left')
        
        # Output file section
        output_frame = ttk.LabelFrame(left_column, text="Output Image", padding=10)
        output_frame.pack(fill='x', pady=10)
        
        tk.Label(output_frame, text="Save decompressed image as:").pack(anchor='w')
        
        output_row = tk.Frame(output_frame)
        output_row.pack(fill='x', pady=5)
        
        self.decompress_output_var = tk.StringVar()
        self.decompress_output_entry = tk.Entry(output_row, textvariable=self.decompress_output_var, width=40)
        self.decompress_output_entry.pack(side='left', padx=5, fill='x', expand=True)
        
        tk.Button(output_row, text="Browse", command=self.browse_decompress_output).pack(side='left')
        
        # Decompress button
        tk.Button(left_column, text="DECOMPRESS", command=self.decompress, 
                 font=('Arial', 12, 'bold'), bg='#2196F3', fg='white',
                 padx=20, pady=10).pack(pady=20)
        
        # Results section
        results_frame = ttk.LabelFrame(left_column, text="Decompression Results", padding=10)
        results_frame.pack(fill='both', expand=True, pady=10)
        
        self.decompress_results = tk.Text(results_frame, height=10, font=('Courier', 9))
        self.decompress_results.pack(fill='both', expand=True)
        self.decompress_results.config(state='disabled')
        
        # === RIGHT COLUMN ===
        # Image preview
        preview_frame = ttk.LabelFrame(right_column, text="Image Preview", padding=10)
        preview_frame.pack(fill='both', expand=True)
        
        self.decompress_preview_label = tk.Label(preview_frame, text="Preview will appear after decompression", 
                                                 bg='lightgray', relief='sunken', borderwidth=2)
        self.decompress_preview_label.pack(fill='both', expand=True)
    
    def browse_compress_input(self):
        filename = filedialog.askopenfilename(
            title="Select Image to Compress",
            filetypes=[
                ("Image files", "*.png *.jpg *.jpeg *.bmp *.gif *.tiff"),
                ("All files", "*.*")
            ]
        )
        if filename:
            self.input_file.set(filename)
            # Auto-set output file
            base = os.path.splitext(filename)[0]
            self.output_file.set(f"{base}_compressed.seq")
            # Load and display preview
            self.load_compress_preview(filename)
    
    def browse_compress_output(self):
        filename = filedialog.asksaveasfilename(
            title="Save Compressed File As",
            defaultextension=".seq",
            filetypes=[("Sequitur files", "*.seq"), ("All files", "*.*")]
        )
        if filename:
            self.output_file.set(filename)
    
    def browse_decompress_input(self):
        filename = filedialog.askopenfilename(
            title="Select Compressed File",
            filetypes=[("Sequitur files", "*.seq"), ("All files", "*.*")]
        )
        if filename:
            self.decompress_input_var.set(filename)
            # Auto-set output file
            base = os.path.splitext(filename)[0]
            self.decompress_output_var.set(f"{base}_decompressed.png")
    
    def browse_decompress_output(self):
        filename = filedialog.asksaveasfilename(
            title="Save Decompressed Image As",
            defaultextension=".png",
            filetypes=[
                ("PNG files", "*.png"),
                ("JPEG files", "*.jpg *.jpeg"),
                ("BMP files", "*.bmp"),
                ("All files", "*.*")
            ]
        )
        if filename:
            self.decompress_output_var.set(filename)
    
    def compress(self):
        input_path = self.input_file.get()
        output_path = self.output_file.get()
        
        if not input_path:
            messagebox.showerror("Error", "Please select an input image!")
            return
        
        if not output_path:
            messagebox.showerror("Error", "Please specify an output file!")
            return
        
        if not os.path.exists(input_path):
            messagebox.showerror("Error", f"Input file not found: {input_path}")
            return
        
        try:
            # Clear previous results
            self.compress_results.config(state='normal')
            self.compress_results.delete(1.0, tk.END)
            self.compress_results.insert(tk.END, "Compressing... Please wait.\n\n")
            self.compress_results.config(state='disabled')
            self.root.update()
            
            # Redirect stdout to capture progress
            import io
            from contextlib import redirect_stdout
            
            output_buffer = io.StringIO()
            with redirect_stdout(output_buffer):
                compress_image(input_path, output_path)
            
            # Get file sizes
            original_size = get_file_size(input_path)
            compressed_size = get_file_size(output_path)
            compression_ratio = (compressed_size / original_size) * 100
            space_saved = original_size - compressed_size
            
            results = f"Original file size:    {original_size:,} bytes ({original_size/1024:.2f} KB)\n"
            results += f"Compressed file size:  {compressed_size:,} bytes ({compressed_size/1024:.2f} KB)\n"
            results += f"Compression ratio:     {compression_ratio:.2f}%\n"
            results += f"Space saved:           {space_saved:,} bytes ({space_saved/1024:.2f} KB)\n"
            
            self.compress_results.config(state='normal')
            self.compress_results.delete(1.0, tk.END)
            self.compress_results.insert(tk.END, results)
            self.compress_results.config(state='disabled')
            
            messagebox.showinfo("Success", f"Compression complete!\n\nSaved to: {output_path}")
            
        except Exception as e:
            messagebox.showerror("Error", f"Compression failed:\n{str(e)}")
            self.compress_results.config(state='normal')
            self.compress_results.insert(tk.END, f"\nError: {str(e)}\n")
            self.compress_results.config(state='disabled')
    
    def decompress(self):
        input_path = self.decompress_input_var.get()
        output_path = self.decompress_output_var.get()
        
        if not input_path:
            messagebox.showerror("Error", "Please select a compressed file!")
            return
        
        if not output_path:
            messagebox.showerror("Error", "Please specify an output image file!")
            return
        
        if not os.path.exists(input_path):
            messagebox.showerror("Error", f"Input file not found: {input_path}")
            return
        
        try:
            # Clear previous results
            self.decompress_results.config(state='normal')
            self.decompress_results.delete(1.0, tk.END)
            self.decompress_results.insert(tk.END, "Decompressing... Please wait.\n\n")
            self.decompress_results.config(state='disabled')
            self.root.update()
            
            # Redirect stdout to capture progress
            import io
            from contextlib import redirect_stdout
            
            output_buffer = io.StringIO()
            with redirect_stdout(output_buffer):
                decompress_image(input_path, output_path)
            
            # Display results
            results = "=" * 50 + "\n"
            results += "DECOMPRESSION RESULTS\n"
            results += "=" * 50 + "\n\n"
            results += output_buffer.getvalue()
            results += "\n" + "=" * 50 + "\n"
            results += f"\nDecompressed image saved to:\n{output_path}\n"
            
            self.decompress_results.config(state='normal')
            self.decompress_results.delete(1.0, tk.END)
            self.decompress_results.insert(tk.END, results)
            self.decompress_results.config(state='disabled')
            
            # Load preview of decompressed image
            self.load_decompress_preview(output_path)
            
            messagebox.showinfo("Success", f"Decompression complete!\n\nSaved to: {output_path}")
            
        except Exception as e:
            messagebox.showerror("Error", f"Decompression failed:\n{str(e)}")
            self.decompress_results.config(state='normal')
            self.decompress_results.insert(tk.END, f"\nError: {str(e)}\n")
            self.decompress_results.config(state='disabled')
    
    def load_compress_preview(self, image_path):
        """Load and display preview of image to be compressed"""
        try:
            img = Image.open(image_path)
            # Calculate resize to fit preview area (max 500x400)
            img.thumbnail((500, 400), Image.Resampling.LANCZOS)
            
            # Convert to PhotoImage
            self.compress_preview_image = ImageTk.PhotoImage(img)
            
            # Update label
            self.compress_preview_label.config(image=self.compress_preview_image, 
                                              text="", bg='white')
        except Exception as e:
            self.compress_preview_label.config(image='', text=f"Error loading preview:\n{str(e)}",
                                              bg='lightgray')
    
    def load_decompress_preview(self, image_path):
        """Load and display preview of decompressed image"""
        try:
            img = Image.open(image_path)
            # Calculate resize to fit preview area (max 500x400)
            img.thumbnail((500, 400), Image.Resampling.LANCZOS)
            
            # Convert to PhotoImage
            self.decompress_preview_image = ImageTk.PhotoImage(img)
            
            # Update label
            self.decompress_preview_label.config(image=self.decompress_preview_image, 
                                                text="", bg='white')
        except Exception as e:
            self.decompress_preview_label.config(image='', text=f"Error loading preview:\n{str(e)}",
                                                bg='lightgray')


def main():
    root = tk.Tk()
    app = SequiturGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
