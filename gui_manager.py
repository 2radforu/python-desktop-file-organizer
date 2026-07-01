import os
import sys
import customtkinter as ctk
from tkinter import filedialog, messagebox
# Import the exact same backend logic we already wrote
from file_manager import SmartFileManager

# Set up the visual look of the application
ctk.set_appearance_mode("System")  # Options: "System", "Dark", "Light"
ctk.set_default_color_theme("blue") # Options: "blue", "green", "dark-blue"

class ModernFileManagerGUI(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        self.title("Smart File Organizer & Backup")
        self.geometry("580x450")
        self.resizable(False, False)
        
        self.manager = SmartFileManager()
        self.target_dir = ctk.StringVar()
        self.backup_dir = ctk.StringVar()
        
        self.load_icon()
        self.create_widgets()

    def load_icon(self):
        icon_ico = "icon.ico"
        icon_png = "icon.png"
        try:
            if os.path.exists(icon_ico) and sys.platform.startswith('win'):
                self.wm_iconbitmap(icon_ico)
            elif os.path.exists(icon_png):
                self.iconphoto(False, ctk.CTkImage(file=icon_png))
        except Exception as e:
            print(f"Icon skipped: {e}")

    def create_widgets(self):
        # --- Title ---
        self.title_label = ctk.CTkLabel(self, text="File Automation Utility", font=ctk.CTkFont(size=22, weight="bold"))
        self.title_label.pack(pady=(25, 20))

        # --- Section 1: Folder to Organize ---
        self.lbl_target = ctk.CTkLabel(self, text="Folder to Organize/Sort:", font=ctk.CTkFont(size=13, weight="bold"))
        self.lbl_target.pack(anchor="w", padx=40, pady=(5, 2))
        
        target_frame = ctk.CTkFrame(self, fg_color="transparent")
        target_frame.pack(fill="x", padx=40, pady=(0, 15))
        
        self.txt_target = ctk.CTkEntry(target_frame, textvariable=self.target_dir, placeholder_text="Select a folder to clean...")
        self.txt_target.pack(side="left", fill="x", expand=True, padx=(0, 10))
        
        self.btn_browse_target = ctk.CTkButton(target_frame, text="Browse", width=90, command=self.browse_target)
        self.btn_browse_target.pack(side="right")

        # --- Section 2: Backup Destination ---
        self.lbl_backup = ctk.CTkLabel(self, text="Backup Destination Folder:", font=ctk.CTkFont(size=13, weight="bold"))
        self.lbl_backup.pack(anchor="w", padx=40, pady=(5, 2))
        
        backup_frame = ctk.CTkFrame(self, fg_color="transparent")
        backup_frame.pack(fill="x", padx=40, pady=(0, 20))
        
        self.txt_backup = ctk.CTkEntry(backup_frame, textvariable=self.backup_dir, placeholder_text="Select backup destination...")
        self.txt_backup.pack(side="left", fill="x", expand=True, padx=(0, 10))
        
        self.btn_browse_backup = ctk.CTkButton(backup_frame, text="Browse", width=90, command=self.browse_backup)
        self.btn_browse_backup.pack(side="right")

        # --- Section 3: Visual Progress Bar ---
        self.progress_bar = ctk.CTkProgressBar(self, width=500)
        self.progress_bar.pack(pady=(10, 15))
        self.progress_bar.set(0) # Start empty

        # --- Section 4: Action Buttons ---
        action_frame = ctk.CTkFrame(self, fg_color="transparent")
        action_frame.pack(fill="x", padx=40, pady=(10, 20))
        
        self.btn_run_sort = ctk.CTkButton(action_frame, text="⚡ Run Organizer", height=40, font=ctk.CTkFont(size=14, weight="bold"), command=self.run_sorting)
        self.btn_run_sort.pack(side="left", fill="x", expand=True, padx=(0, 5))
        
        self.btn_run_backup = ctk.CTkButton(action_frame, text="💾 Run Backup Only", height=40, font=ctk.CTkFont(size=14, weight="bold"), fg_color="gray", hover_color="#555555", command=self.run_backup)
        self.btn_run_backup.pack(side="right", fill="x", expand=True, padx=(5, 0))

        # --- Section 5: Theme Toggle Menu ---
        theme_frame = ctk.CTkFrame(self, fg_color="transparent")
        theme_frame.pack(side="bottom", fill="x", padx=40, pady=(0, 15))
        
        self.lbl_theme = ctk.CTkLabel(theme_frame, text="Theme Mode:", font=ctk.CTkFont(size=11))
        self.lbl_theme.pack(side="left", padx=(0, 5))
        
        self.theme_menu = ctk.CTkOptionMenu(theme_frame, values=["Dark", "Light", "System"], width=100, command=self.change_theme)
        self.theme_menu.pack(side="left")
        self.theme_menu.set("Dark") # Set default dropdown visual
        ctk.set_appearance_mode("Dark")

    def browse_target(self):
        folder = filedialog.askdirectory()
        if folder:
            self.target_dir.set(folder)

    def browse_backup(self):
        folder = filedialog.askdirectory()
        if folder:
            self.backup_dir.set(folder)

    def change_theme(self, choice):
        ctk.set_appearance_mode(choice)

    def run_sorting(self):
        target = self.target_dir.get()
        if not target or not os.path.exists(target):
            messagebox.showerror("Error", "Please select a valid folder to organize.")
            return
        
        self.progress_bar.set(0.4) # Fill halfway to show it's working
        self.update_idletasks()
        
        self.manager.sort_folder(target)
        
        backup = self.backup_dir.get()
        if backup and os.path.exists(backup):
            self.manager.backup_directory(target, backup)
            self.progress_bar.set(1.0) # Fill completely
            messagebox.showinfo("Success", "Folder successfully sorted and backed up!")
        else:
            self.progress_bar.set(1.0)
            messagebox.showinfo("Success", "Folder successfully sorted!")
        
        self.progress_bar.set(0) # Reset bar

    def run_backup(self):
        target = self.target_dir.get()
        backup = self.backup_dir.get()
        if not target or not os.path.exists(target):
            messagebox.showerror("Error", "Please select a valid source folder.")
            return
        if not backup or not os.path.exists(backup):
            messagebox.showerror("Error", "Please select a valid destination folder.")
            return
            
        self.progress_bar.set(0.5)
        self.update_idletasks()
        
        self.manager.backup_directory(target, backup)
        
        self.progress_bar.set(1.0)
        messagebox.showinfo("Success", "Backup archive created successfully!")
        self.progress_bar.set(0)

if __name__ == "__main__":
    app = ModernFileManagerGUI()
    app.mainloop()
