import customtkinter as ctk
import threading
import tkinter as tk
from tkinter import filedialog
import os
import sys

# Import the downloader logic
try:
    import downloader
except ImportError:
    # Handle case where GUI is run from a different directory
    sys.path.append(os.path.dirname(os.path.abspath(__file__)))
    import downloader

# Configuration
ctk.set_appearance_mode("System")  # Modes: "System" (standard), "Dark", "Light"
ctk.set_default_color_theme("blue")  # Themes: "blue" (standard), "green", "dark-blue"

class App(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("High Quality YouTube Downloader")
        self.geometry("700x500")

        # Layout Grid Config
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(3, weight=1) # Log area expands

        # Title
        self.label_title = ctk.CTkLabel(self, text="YouTube Downloader", font=ctk.CTkFont(size=24, weight="bold"))
        self.label_title.grid(row=0, column=0, padx=20, pady=(20, 10))

        # Input Frame
        self.input_frame = ctk.CTkFrame(self)
        self.input_frame.grid(row=1, column=0, padx=20, pady=10, sticky="ew")
        self.input_frame.grid_columnconfigure(1, weight=1)

        self.label_url = ctk.CTkLabel(self.input_frame, text="Video URL:")
        self.label_url.grid(row=0, column=0, padx=10, pady=10)
        
        self.entry_url = ctk.CTkEntry(self.input_frame, placeholder_text="Paste YouTube link here...")
        self.entry_url.grid(row=0, column=1, padx=10, pady=10, sticky="ew")

        self.btn_cookies = ctk.CTkButton(self.input_frame, text="Select cookies.txt", command=self.select_cookies, width=120)
        self.btn_cookies.grid(row=0, column=2, padx=10, pady=10)

        # Status / Progress Frame
        self.status_frame = ctk.CTkFrame(self)
        self.status_frame.grid(row=2, column=0, padx=20, pady=10, sticky="ew")
        self.status_frame.grid_columnconfigure(0, weight=1)

        self.btn_download = ctk.CTkButton(self.status_frame, text="Download", command=self.start_download_thread, height=40, font=ctk.CTkFont(size=16))
        self.btn_download.grid(row=0, column=0, padx=20, pady=10, sticky="ew")

        self.progress_bar = ctk.CTkProgressBar(self.status_frame)
        self.progress_bar.grid(row=1, column=0, padx=20, pady=(0, 10), sticky="ew")
        self.progress_bar.set(0)

        self.label_status = ctk.CTkLabel(self.status_frame, text="Ready")
        self.label_status.grid(row=2, column=0, padx=20, pady=(0, 10))

        # Log Area
        self.textbox_log = ctk.CTkTextbox(self, width=250)
        self.textbox_log.grid(row=3, column=0, padx=20, pady=20, sticky="nsew")
        self.textbox_log.insert("0.0", "Logs will appear here...\n")
        self.textbox_log.configure(state="disabled")

        # Internal State
        self.cookies_path = None
        if os.path.exists("cookies.txt"):
            self.cookies_path = "cookies.txt"
            self.log(f"Auto-detected local cookies.txt")
            self.btn_cookies.configure(fg_color="green", text="Cookies Selected")

    def select_cookies(self):
        filename = filedialog.askopenfilename(title="Select cookies.txt", filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")])
        if filename:
            self.cookies_path = filename
            self.log(f"Selected cookies: {filename}")
            self.btn_cookies.configure(fg_color="green", text="Cookies Selected")

    def log(self, message):
        self.textbox_log.configure(state="normal")
        self.textbox_log.insert("end", message + "\n")
        self.textbox_log.see("end")
        self.textbox_log.configure(state="disabled")

    def progress_hook(self, d):
        if d['status'] == 'downloading':
            # Ensure consistent state for downloading
            try:
                self.progress_bar.configure(mode="determinate")
                self.progress_bar.stop() 
            except: pass

            try:
                # Calculate percentage manually for reliability
                total = d.get('total_bytes') or d.get('total_bytes_estimate')
                downloaded = d.get('downloaded_bytes', 0)
                
                if total:
                    percent = downloaded / total
                    self.progress_bar.set(percent)
                    
                    # Format for display
                    p_str = f"{percent*100:.1f}%"
                    eta_str = d.get('_eta_str', '?')
                    self.label_status.configure(text=f"Downloading: {p_str} | ETA: {eta_str}s")
                else:
                    # Fallback if no total bytes (e.g. HLS streams sometimes)
                    self.label_status.configure(text="Downloading... (Size unknown)")
            except Exception as e:
                # print(f"Progress Error: {e}") # Debug only
                pass
        elif d['status'] == 'finished':
            # Switch to indeterminate (pulsing) for the processing/merging phase
            self.progress_bar.configure(mode="indeterminate")
            self.progress_bar.start()
            self.label_status.configure(text="Processing & Merging... (Please wait)")
            self.log("Download finished. Processing/Merging...")

    def start_download_thread(self):
        url = self.entry_url.get().strip()
        if not url:
            self.label_status.configure(text="Error: No URL provided", text_color="red")
            return

        self.btn_download.configure(state="disabled")
        self.label_status.configure(text="Starting...", text_color=("black", "white"))
        self.progress_bar.set(0)
        self.progress_bar.configure(mode="determinate") # Reset mode
        
        thread = threading.Thread(target=self.run_download, args=(url,))
        thread.start()

    def run_download(self, url):
        try:
            self.log(f"Starting download for: {url}")
            downloader.download_video(url, self.cookies_path, self.progress_hook)
            self.log("Process Completed Successfully.")
            
            # Reset UI validation
            self.progress_bar.stop()
            self.progress_bar.configure(mode="determinate")
            self.progress_bar.set(1)
            
            self.label_status.configure(text="Success!", text_color="green")
            self.entry_url.delete(0, "end")
        except Exception as e:
            self.log(f"Error: {str(e)}")
            self.progress_bar.stop()
            self.progress_bar.configure(mode="determinate")
            
            # Smart Error Handling
            err_msg = str(e).lower()
            if "sign in" in err_msg or "bot" in err_msg or "confirm you're not a bot" in err_msg:
                user_msg = "Error: YouTube requires cookies (Bot Protection)."
            elif "cookie" in err_msg and ("expire" in err_msg or "invalid" in err_msg):
                user_msg = "Error: Cookies expired or invalid. Update cookies.txt."
            elif "private video" in err_msg:
                user_msg = "Error: Video is private. access restricted."
            else:
                user_msg = "Download Failed. Check logs for details."
                
            self.label_status.configure(text=user_msg, text_color="red")
        finally:
            self.btn_download.configure(state="normal")

if __name__ == "__main__":
    app = App()
    app.mainloop()
