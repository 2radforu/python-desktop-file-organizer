import os
import sys
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from file_manager import SmartFileManager

class FileManagerGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Smart File Organizer & Backup")
        self.root.geometry("550x350")
        self.root.resizable(False, False)
        
        self.load_icon()
        self.manager = SmartFileManager()
        self.target_dir = tk.StringVar()
        self.backup_dir = tk.StringVar()
        self.create_widgets()

    def load_icon(self):
        icon_ico = "icon.ico"
        icon_png = "icon.png"
        try:
            if os.path.exists(icon_ico) and sys.platform.startswith('win'):
                self.root.iconbitmap(icon_ico)
            elif os.path.exists(icon_png):
                img = tk.PhotoImage(file=icon_png)
                self.root.iconphoto(True, img)
        except Exception as e:
            print(f"Icon skipped: {e}")

    def create_widgets(self):
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.pack(fill=tk.BOTH, expand=True)

        title_label = ttk.Label(main_frame, text="File Automation Utility", font=("Arial", 16, "bold"))
        title_label.pack(pady=(0, 20))

        lbl_target = ttk.Label(main_frame, text="Folder to Organize/Sort:", font=("Arial", 10, "bold"))
        lbl_target.pack(anchor=tk.W, pady=(5, 2))
        
        target_frame = ttk.Frame(main_frame)
        target_frame.pack(fill=tk.X, pady=(0, 10))
        
        txt_target = ttk.Entry(target_frame, textvariable=self.target_dir, width=45)
        txt_target.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 5))
        
        btn_browse_target = ttk.Button(target_frame, text="Browse...", command=self.browse_target)
        btn_browse_target.pack(side=tk.RIGHT)

        lbl_backup = ttk.Label(main_frame, text="Backup Destination Folder:", font=("Arial", 10, "bold"))
        lbl_backup.pack(anchor=tk.W, pady=(5, 2))
        
        backup_frame = ttk.Frame(main_frame)
        backup_frame.pack(fill=tk.X, pady=(0, 20))
        
        txt_backup = ttk.Entry(backup_frame, textvariable=self.backup_dir, width=45)
        txt_backup.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 5))
        
        btn_browse_backup = ttk.Button(backup_frame, text="Browse...", command=self.browse_backup)
        btn_browse_backup.pack(side=tk.RIGHT)

        action_frame = ttk.Frame(main_frame)
        action_frame.pack(fill=tk.X, pady=(10, 0))
        
        self.btn_run_sort = ttk.Button(action_frame, text="⚡ Run Organizer", command=self.run_sorting, padding=10)
        self.btn_run_sort.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 5))
        
        self.btn_run_backup = ttk.Button(action_frame, text="💾 Run Backup Only", command=self.run_backup, padding=10)
        self.btn_run_backup.pack(side=tk.RIGHT, fill=tk.X, expand=True, padx=(5, 0))

    def browse_target(self):
        folder = filedialog.askdirectory()
        if folder:
            self.target_dir.set(folder)

    def browse_backup(self):
        folder = filedialog.askdirectory()
        if folder:
            self.backup_dir.set(folder)

    def run_sorting(self):
        target = self.target_dir.get()
        if not target or not os.path.exists(target):
            messagebox.showerror("Error", "Please select a valid folder to organize.")
            return
        self.manager.sort_folder(target)
        backup = self.backup_dir.get()
        if backup and os.path.exists(backup):
            self.manager.backup_directory(target, backup)
            messagebox.showinfo("Success", "Folder successfully sorted and backed up!")
        else:
            messagebox.showinfo("Success", "Folder successfully sorted!")

    def run_backup(self):
        target = self.target_dir.get()
        backup = self.backup_dir.get()
        if not target or not os.path.exists(target):
            messagebox.showerror("Error", "Please select a valid source folder.")
            return
        if not backup or not os.path.exists(backup):
            messagebox.showerror("Error", "Please select a valid destination folder.")
            return
        self.manager.backup_directory(target, backup)
        messagebox.showinfo("Success", "Backup archive created successfully!")

# Basic, straightforward start block to fix the __main__ module bug
root = tk.Tk()
app = FileManagerGUI(root)
root.mainloop()
