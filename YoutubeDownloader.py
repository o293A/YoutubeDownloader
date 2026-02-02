import os
import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext, ttk
import yt_dlp
from concurrent.futures import ThreadPoolExecutor
import time
import threading
import random


class DownloadModeSelector:
    """Initial window to select download mode"""
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("YouTube Downloader")
        self.root.geometry("500x400")
        self.root.resizable(False, False)
        self.root.configure(bg='#1e1e1e')
        
        self.selected_mode = None
        
        # Title
        title_frame = tk.Frame(self.root, bg='#2c3e50')
        title_frame.pack(fill="x")
        
        title = tk.Label(
            title_frame,
            text="🎵 YouTube Downloader",
            font=("Arial", 20, "bold"),
            fg="white",
            bg='#2c3e50'
        )
        title.pack(pady=20)
        
        # Subtitle
        subtitle = tk.Label(
            self.root,
            text="Select download format",
            font=("Arial", 12),
            fg="#a0a0a0",
            bg='#1e1e1e'
        )
        subtitle.pack(pady=(20, 30))
        
        # Buttons frame
        buttons_frame = tk.Frame(self.root, bg='#1e1e1e')
        buttons_frame.pack(expand=True, padx=40)
        
        # MP3 Button
        mp3_btn = tk.Button(
            buttons_frame,
            text="🎵 MP3 Audio\n(Fast Download)",
            command=self.select_mp3,
            bg='#e74c3c',
            fg='white',
            font=('Arial', 14, 'bold'),
            width=20,
            height=4,
            cursor='hand2',
            relief='flat',
            bd=0
        )
        mp3_btn.pack(pady=15)
        
        # MP4 Button
        mp4_btn = tk.Button(
            buttons_frame,
            text="🎬 MP4 Video\n(Robust Download)",
            command=self.select_mp4,
            bg='#c0392b',
            fg='white',
            font=('Arial', 14, 'bold'),
            width=20,
            height=4,
            cursor='hand2',
            relief='flat',
            bd=0
        )
        mp4_btn.pack(pady=15)
        
        # Footer
        footer = tk.Label(
            self.root,
            text="Powered by yt-dlp",
            font=("Arial", 8),
            fg="#606060",
            bg='#1e1e1e'
        )
        footer.pack(side="bottom", pady=10)
        
    def select_mp3(self):
        self.selected_mode = "mp3"
        self.root.destroy()
        
    def select_mp4(self):
        self.selected_mode = "mp4"
        self.root.destroy()
        
    def run(self):
        self.root.mainloop()
        return self.selected_mode


class YouTubeMP3Downloader:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("⚡ YouTube MP3 Downloader")
        self.root.geometry("600x500")
        self.root.resizable(True, True)
        
        # Variables
        self.download_folder = tk.StringVar()
        self.is_downloading = False
        
        # Optimized configuration for speed
        self.ydl_opts = {
            'format': 'bestaudio[ext=m4a]/bestaudio/best',
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '128',
            }],
            'outtmpl': '%(title)s.%(ext)s',
            'noplaylist': True,
            'no_warnings': True,
            'quiet': False,
            'extractaudio': True,
            'audioformat': 'mp3',
            'audioquality': '128',
            'retries': 3,
            'fragment_retries': 3,
            'skip_unavailable_fragments': True,
            'concurrent_fragment_downloads': 4,
        }
        
        self.setup_ui()
        self.setup_default_folder()
        
    def setup_ui(self):
        # Title
        title_frame = tk.Frame(self.root, bg="#2c3e50")
        title_frame.pack(fill="x", padx=0, pady=0)
        
        title_label = tk.Label(title_frame, text="⚡ YOUTUBE MP3 DOWNLOADER", 
                              font=("Arial", 16, "bold"), fg="white", bg="#2c3e50")
        title_label.pack(pady=15)
        
        # Download folder
        folder_frame = tk.Frame(self.root)
        folder_frame.pack(pady=10, padx=20, fill="x")
        
        tk.Label(folder_frame, text="📁 Download Folder:", 
                font=("Arial", 10, "bold")).pack(anchor="w")
        
        folder_select_frame = tk.Frame(folder_frame)
        folder_select_frame.pack(fill="x", pady=5)
        
        self.folder_entry = tk.Entry(folder_select_frame, textvariable=self.download_folder, 
                                   font=("Arial", 9), state="readonly")
        self.folder_entry.pack(side="left", fill="x", expand=True)
        
        tk.Button(folder_select_frame, text="📂", command=self.select_folder,
                 font=("Arial", 10), width=3).pack(side="right", padx=(5, 0))
        
        # URL input area
        urls_frame = tk.Frame(self.root)
        urls_frame.pack(pady=10, padx=20, fill="both", expand=True)
        
        tk.Label(urls_frame, text="🔗 YouTube Links (one per line or space-separated):", 
                font=("Arial", 10, "bold")).pack(anchor="w")
        
        self.urls_textbox = scrolledtext.ScrolledText(urls_frame, height=8, font=("Arial", 9))
        self.urls_textbox.pack(fill="both", expand=True, pady=5)
        self.urls_textbox.bind('<Control-Return>', lambda e: self.start_download())
        
        # Buttons
        button_frame = tk.Frame(self.root)
        button_frame.pack(pady=15, padx=20, fill="x")
        
        self.download_btn = tk.Button(button_frame, text="🚀 DOWNLOAD", 
                                     command=self.start_download,
                                     bg="#e74c3c", fg="white", 
                                     font=("Arial", 14, "bold"),
                                     height=2)
        self.download_btn.pack(side="left", fill="x", expand=True, padx=(0, 5))
        
        self.clear_btn = tk.Button(button_frame, text="🗑️ CLEAR", 
                                  command=self.clear_urls,
                                  bg="#95a5a6", fg="white",
                                  font=("Arial", 12, "bold"),
                                  height=2, width=12)
        self.clear_btn.pack(side="right", padx=(5, 0))
        
        # Log area
        log_frame = tk.Frame(self.root)
        log_frame.pack(pady=10, padx=20, fill="both", expand=True)
        
        tk.Label(log_frame, text="📊 Status:", font=("Arial", 10, "bold")).pack(anchor="w")
        
        self.log_text = scrolledtext.ScrolledText(log_frame, height=8, font=("Courier", 8))
        self.log_text.pack(fill="both", expand=True, pady=5)
        
        # Status bar
        self.status_frame = tk.Frame(self.root, bg="#34495e")
        self.status_frame.pack(fill="x", side="bottom")
        
        self.status_label = tk.Label(self.status_frame, text="✅ Ready to download (MP3 128kbps)", 
                                   fg="white", bg="#34495e", font=("Arial", 9))
        self.status_label.pack(pady=5)
        
    def setup_default_folder(self):
        default_folder = os.path.join(os.path.expanduser("~"), "Downloads", "YouTube_MP3")
        os.makedirs(default_folder, exist_ok=True)
        self.download_folder.set(default_folder)
        
    def select_folder(self):
        folder = filedialog.askdirectory(title="Choose Download Folder")
        if folder:
            self.download_folder.set(folder)
            
    def clear_urls(self):
        self.urls_textbox.delete(1.0, tk.END)
        self.log_text.delete(1.0, tk.END)
        self.log("🗑️ URLs cleared")
        
    def log(self, message):
        timestamp = time.strftime("%H:%M:%S")
        self.log_text.insert(tk.END, f"[{timestamp}] {message}\n")
        self.log_text.see(tk.END)
        self.root.update_idletasks()
        
    def update_status(self, message):
        self.status_label.config(text=message)
        self.root.update_idletasks()
        
    def start_download(self):
        if self.is_downloading:
            return
            
        urls_input = self.urls_textbox.get(1.0, tk.END).strip()
        
        if not urls_input:
            messagebox.showerror("Error", "Please enter at least one YouTube link!")
            return
            
        folder = self.download_folder.get()
        if not folder:
            messagebox.showerror("Error", "Please select a folder!")
            return
            
        # Extract URLs
        urls = []
        for line in urls_input.split('\n'):
            line_urls = [url.strip() for url in line.replace(',', ' ').split() if url.strip()]
            urls.extend(line_urls)
            
        if not urls:
            messagebox.showerror("Error", "No valid links found!")
            return
            
        # Change to download folder
        os.makedirs(folder, exist_ok=True)
        original_dir = os.getcwd()
        os.chdir(folder)
        
        # Disable buttons
        self.is_downloading = True
        self.download_btn.config(state="disabled", text="⏳ DOWNLOADING...")
        self.clear_btn.config(state="disabled")
        
        # Start download in thread
        thread = threading.Thread(target=self.download_thread, args=(urls, original_dir))
        thread.daemon = True
        thread.start()
        
    def download_thread(self, urls, original_dir):
        try:
            self.log(f"🚀 Starting {len(urls)} download(s)")
            self.update_status(f"🔄 Downloading {len(urls)} video(s)...")
            
            start_time = time.time()
            success_count = 0
            
            if len(urls) == 1:
                # Single download
                if self.download_single(urls[0]):
                    success_count = 1
            else:
                # Parallel downloads
                with ThreadPoolExecutor(max_workers=3) as executor:
                    futures = [executor.submit(self.download_single, url) for url in urls]
                    
                    for i, future in enumerate(futures):
                        if future.result():
                            success_count += 1
                        self.update_status(f"📊 {i+1}/{len(urls)} completed - {success_count} successful")
            
            total_time = time.time() - start_time
            self.log(f"✅ Complete! {success_count}/{len(urls)} successful in {total_time:.1f}s")
            self.update_status(f"✅ Complete! {success_count}/{len(urls)} downloads successful")
            
            messagebox.showinfo("Complete!", 
                              f"Download complete!\n\n"
                              f"Successful: {success_count}/{len(urls)}\n"
                              f"Time: {total_time:.1f}s\n"
                              f"Folder: {self.download_folder.get()}")
            
        except Exception as e:
            self.log(f"❌ Critical error: {e}")
            messagebox.showerror("Error", f"Critical error:\n{e}")
        finally:
            # Re-enable buttons
            self.is_downloading = False
            self.download_btn.config(state="normal", text="🚀 DOWNLOAD")
            self.clear_btn.config(state="normal")
            self.update_status("✅ Ready to download (MP3 128kbps)")
            os.chdir(original_dir)
            
    def download_single(self, url):
        try:
            start_time = time.time()
            
            with yt_dlp.YoutubeDL(self.ydl_opts) as ydl:
                # Get info
                info = ydl.extract_info(url, download=False)
                title = info.get('title', 'Unknown')
                if len(title) > 50:
                    title = title[:50] + "..."
                
                self.log(f"🎵 {title}")
                
                # Download
                ydl.download([url])
                
                elapsed = time.time() - start_time
                self.log(f"✅ Complete in {elapsed:.1f}s - {title}")
                
                return True
                
        except Exception as e:
            error_msg = str(e)[:100] + "..." if len(str(e)) > 100 else str(e)
            self.log(f"❌ Error: {error_msg}")
            return False
            
    def run(self):
        self.root.mainloop()


class YouTubeMP4Downloader:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("🎬 YouTube MP4 Downloader")
        self.root.geometry("700x600")
        self.root.resizable(True, True)
        
        # Variables
        self.download_folder = tk.StringVar()
        self.is_downloading = False
        self.quality_var = tk.StringVar(value="720p")
        self.retry_count = tk.IntVar(value=5)
        
        # Rotating user agents to avoid detection
        self.user_agents = [
            'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
            'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
            'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
            'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:89.0) Gecko/20100101 Firefox/89.0',
            'Mozilla/5.0 (Macintosh; Intel Mac OS X 10.15; rv:89.0) Gecko/20100101 Firefox/89.0'
        ]
        
        self.setup_ui()
        self.setup_default_folder()
        
    def get_ydl_opts(self, attempt=0):
        quality_formats = {
            "1080p": "best[height<=1080][ext=mp4]/best[height<=1080]/bestvideo[height<=1080]+bestaudio/best[ext=mp4]/best",
            "720p": "best[height<=720][ext=mp4]/best[height<=720]/bestvideo[height<=720]+bestaudio/best[ext=mp4]/best",
            "480p": "best[height<=480][ext=mp4]/best[height<=480]/bestvideo[height<=480]+bestaudio/best[ext=mp4]/best",
            "360p": "best[height<=360][ext=mp4]/best[height<=360]/bestvideo[height<=360]+bestaudio/best[ext=mp4]/best",
            "best": "best[ext=mp4]/best/bestvideo+bestaudio/best"
        }
        
        opts = {
            'format': quality_formats[self.quality_var.get()],
            'outtmpl': '%(title)s.%(ext)s',
            'noplaylist': True,
            'no_warnings': True,
            'quiet': False,
            'retries': self.retry_count.get(),
            'fragment_retries': self.retry_count.get(),
            'skip_unavailable_fragments': True,
            'concurrent_fragment_downloads': 3,
            'merge_output_format': 'mp4',
            'writesubtitles': False,
            'writeautomaticsub': False,
            'http_headers': {
                'User-Agent': random.choice(self.user_agents),
            },
            'sleep_interval': 0.5,
            'max_sleep_interval': 2,
            'sleep_interval_subtitles': 0.5,
            'extractor_retries': 3,
            'file_access_retries': 3,
            'no_check_certificate': True,
            'prefer_insecure': False,
        }
        
        # Progressive strategies on failure
        if attempt == 1:
            opts['format'] = 'worst[ext=mp4]/worst'
        elif attempt == 2:
            opts['format'] = 'best/worst'
            opts['sleep_interval'] = 2
        elif attempt >= 3:
            opts['format'] = '18/worst'  # Format 18 = MP4 360p very compatible
            opts['sleep_interval'] = 3
            opts['http_headers']['User-Agent'] = random.choice(self.user_agents)
        
        return opts
        
    def setup_ui(self):
        # Title
        title_frame = tk.Frame(self.root, bg="#8b0000")
        title_frame.pack(fill="x", padx=0, pady=0)
        
        title_label = tk.Label(title_frame, text="🎬 YOUTUBE MP4 DOWNLOADER", 
                              font=("Arial", 16, "bold"), fg="white", bg="#8b0000")
        title_label.pack(pady=15)
        
        # Download folder
        folder_frame = tk.Frame(self.root)
        folder_frame.pack(pady=10, padx=20, fill="x")
        
        tk.Label(folder_frame, text="📁 Download Folder:", 
                font=("Arial", 10, "bold")).pack(anchor="w")
        
        folder_select_frame = tk.Frame(folder_frame)
        folder_select_frame.pack(fill="x", pady=5)
        
        self.folder_entry = tk.Entry(folder_select_frame, textvariable=self.download_folder, 
                                   font=("Arial", 9), state="readonly")
        self.folder_entry.pack(side="left", fill="x", expand=True)
        
        tk.Button(folder_select_frame, text="📂", command=self.select_folder,
                 font=("Arial", 10), width=3).pack(side="right", padx=(5, 0))
        
        # Advanced options
        options_frame = tk.Frame(self.root)
        options_frame.pack(pady=5, padx=20, fill="x")
        
        options_line1 = tk.Frame(options_frame)
        options_line1.pack(fill="x", pady=2)
        
        tk.Label(options_line1, text="🎥 Quality:", font=("Arial", 10, "bold")).pack(side="left")
        quality_combo = ttk.Combobox(options_line1, textvariable=self.quality_var,
                                   values=["best", "1080p", "720p", "480p", "360p"],
                                   state="readonly", width=8)
        quality_combo.pack(side="left", padx=(5, 15))
        
        tk.Label(options_line1, text="🔄 Retries:", font=("Arial", 10, "bold")).pack(side="left")
        retry_spin = tk.Spinbox(options_line1, from_=3, to=10, width=5, textvariable=self.retry_count)
        retry_spin.pack(side="left", padx=(5, 0))
        
        # URL input area
        urls_frame = tk.Frame(self.root)
        urls_frame.pack(pady=10, padx=20, fill="both", expand=True)
        
        tk.Label(urls_frame, text="🔗 YouTube Links (one per line or space-separated):", 
                font=("Arial", 10, "bold")).pack(anchor="w")
        
        self.urls_textbox = scrolledtext.ScrolledText(urls_frame, height=7, font=("Arial", 9))
        self.urls_textbox.pack(fill="both", expand=True, pady=5)
        self.urls_textbox.bind('<Control-Return>', lambda e: self.start_download())
        
        # Buttons
        button_frame = tk.Frame(self.root)
        button_frame.pack(pady=15, padx=20, fill="x")
        
        self.download_btn = tk.Button(button_frame, text="🎬 DOWNLOAD MP4", 
                                     command=self.start_download,
                                     bg="#c0392b", fg="white", 
                                     font=("Arial", 14, "bold"),
                                     height=2)
        self.download_btn.pack(side="left", fill="x", expand=True, padx=(0, 5))
        
        self.clear_btn = tk.Button(button_frame, text="🗑️ CLEAR", 
                                  command=self.clear_urls,
                                  bg="#95a5a6", fg="white",
                                  font=("Arial", 12, "bold"),
                                  height=2, width=12)
        self.clear_btn.pack(side="right", padx=(5, 0))
        
        # Log area
        log_frame = tk.Frame(self.root)
        log_frame.pack(pady=10, padx=20, fill="both", expand=True)
        
        tk.Label(log_frame, text="📊 Status:", font=("Arial", 10, "bold")).pack(anchor="w")
        
        self.log_text = scrolledtext.ScrolledText(log_frame, height=10, font=("Courier", 8))
        self.log_text.pack(fill="both", expand=True, pady=5)
        
        # Status bar
        self.status_frame = tk.Frame(self.root, bg="#2c3e50")
        self.status_frame.pack(fill="x", side="bottom")
        
        self.status_label = tk.Label(self.status_frame, text="✅ Ready to download (MP4) - Robust Mode", 
                                   fg="white", bg="#2c3e50", font=("Arial", 9))
        self.status_label.pack(pady=5)
        
    def setup_default_folder(self):
        default_folder = os.path.join(os.path.expanduser("~"), "Downloads", "YouTube_MP4")
        os.makedirs(default_folder, exist_ok=True)
        self.download_folder.set(default_folder)
        
    def select_folder(self):
        folder = filedialog.askdirectory(title="Choose Download Folder")
        if folder:
            self.download_folder.set(folder)
            
    def clear_urls(self):
        self.urls_textbox.delete(1.0, tk.END)
        self.log_text.delete(1.0, tk.END)
        self.log("🗑️ URLs cleared")
        
    def log(self, message):
        timestamp = time.strftime("%H:%M:%S")
        self.log_text.insert(tk.END, f"[{timestamp}] {message}\n")
        self.log_text.see(tk.END)
        self.root.update_idletasks()
        
    def update_status(self, message):
        self.status_label.config(text=message)
        self.root.update_idletasks()
        
    def start_download(self):
        if self.is_downloading:
            return
            
        urls_input = self.urls_textbox.get(1.0, tk.END).strip()
        
        if not urls_input:
            messagebox.showerror("Error", "Please enter at least one YouTube link!")
            return
            
        folder = self.download_folder.get()
        if not folder:
            messagebox.showerror("Error", "Please select a folder!")
            return
            
        # Extract URLs
        urls = []
        for line in urls_input.split('\n'):
            line_urls = [url.strip() for url in line.replace(',', ' ').split() if url.strip()]
            urls.extend(line_urls)
            
        if not urls:
            messagebox.showerror("Error", "No valid links found!")
            return
            
        # Change to download folder
        os.makedirs(folder, exist_ok=True)
        original_dir = os.getcwd()
        os.chdir(folder)
        
        # Disable buttons
        self.is_downloading = True
        self.download_btn.config(state="disabled", text="⏳ DOWNLOADING...")
        self.clear_btn.config(state="disabled")
        
        # Start download in thread
        thread = threading.Thread(target=self.download_thread, args=(urls, original_dir))
        thread.daemon = True
        thread.start()
        
    def download_thread(self, urls, original_dir):
        try:
            quality = self.quality_var.get()
            retries = self.retry_count.get()
            self.log(f"🎬 Starting {len(urls)} download(s) at {quality} ({retries} max retries)")
            self.update_status(f"🔄 Downloading {len(urls)} video(s) MP4...")
            
            start_time = time.time()
            success_count = 0
            
            # Sequential download to avoid blocking
            for i, url in enumerate(urls):
                self.update_status(f"📊 {i+1}/{len(urls)} - Downloading...")
                if self.download_single_robust(url, i+1, len(urls)):
                    success_count += 1
                    
                # Pause between downloads to avoid blocking
                if i < len(urls) - 1:
                    time.sleep(random.uniform(1, 3))
            
            total_time = time.time() - start_time
            success_rate = (success_count / len(urls)) * 100
            
            self.log(f"✅ COMPLETE! {success_count}/{len(urls)} successful ({success_rate:.1f}%) in {total_time:.1f}s")
            self.update_status(f"✅ Complete! {success_count}/{len(urls)} downloads successful")
            
            messagebox.showinfo("Complete!", 
                              f"Download complete!\n\n"
                              f"Successful: {success_count}/{len(urls)} ({success_rate:.1f}%)\n"
                              f"Quality: {quality}\n"
                              f"Time: {total_time:.1f}s\n"
                              f"Folder: {self.download_folder.get()}")
            
        except Exception as e:
            self.log(f"❌ Critical error: {e}")
            messagebox.showerror("Error", f"Critical error:\n{e}")
        finally:
            # Re-enable buttons
            self.is_downloading = False
            self.download_btn.config(state="normal", text="🎬 DOWNLOAD MP4")
            self.clear_btn.config(state="normal")
            self.update_status("✅ Ready to download (MP4) - Robust Mode")
            os.chdir(original_dir)
            
    def download_single_robust(self, url, current, total):
        """Download with multiple attempts and strategies"""
        max_attempts = 4
        
        for attempt in range(max_attempts):
            try:
                start_time = time.time()
                
                with yt_dlp.YoutubeDL(self.get_ydl_opts(attempt)) as ydl:
                    # Get info
                    info = ydl.extract_info(url, download=False)
                    title = info.get('title', 'Unknown')
                    duration = info.get('duration', 0)
                    
                    if len(title) > 50:
                        title = title[:50] + "..."
                    
                    duration_str = f"{duration//60}m{duration%60}s" if duration else "?"
                    
                    if attempt > 0:
                        self.log(f"🔄 Attempt {attempt+1}/4: {title} ({duration_str})")
                    else:
                        self.log(f"🎬 [{current}/{total}] {title} ({duration_str})")
                    
                    # Download
                    ydl.download([url])
                    
                    elapsed = time.time() - start_time
                    success_msg = f"✅ [{current}/{total}] Complete in {elapsed:.1f}s - {title}"
                    if attempt > 0:
                        success_msg += f" (after {attempt+1} attempts)"
                    self.log(success_msg)
                    
                    return True
                    
            except Exception as e:
                error_msg = str(e)
                
                # Identify error type
                if "403" in error_msg or "Forbidden" in error_msg:
                    error_type = "Access forbidden"
                elif "404" in error_msg or "not found" in error_msg:
                    error_type = "Video not found"
                elif "age" in error_msg.lower() or "sign in" in error_msg.lower():
                    error_type = "Age restriction"
                elif "private" in error_msg.lower() or "unavailable" in error_msg.lower():
                    error_type = "Private/unavailable video"
                else:
                    error_type = "Network error"
                
                if attempt < max_attempts - 1:
                    wait_time = (attempt + 1) * 2
                    self.log(f"⚠️ [{current}/{total}] {error_type} - Retry in {wait_time}s...")
                    time.sleep(wait_time)
                else:
                    short_error = error_msg[:80] + "..." if len(error_msg) > 80 else error_msg
                    self.log(f"❌ [{current}/{total}] FAILED: {error_type} - {short_error}")
                    return False
        
        return False
            
    def run(self):
        self.root.mainloop()


def check_dependencies():
    """Quick dependency check"""
    try:
        import yt_dlp
        return True
    except ImportError:
        messagebox.showerror("Missing Dependency", 
                           "yt-dlp is not installed!\n\n"
                           "Install it with:\n"
                           "pip install yt-dlp")
        return False


def main():
    if not check_dependencies():
        print("❌ Setup failed")
        return
    
    try:
        # Show mode selector
        selector = DownloadModeSelector()
        mode = selector.run()
        
        if mode == "mp3":
            app = YouTubeMP3Downloader()
            app.run()
        elif mode == "mp4":
            app = YouTubeMP4Downloader()
            app.run()
        
    except Exception as e:
        messagebox.showerror("Error", f"Launch error:\n{e}")


if __name__ == "__main__":
    main()