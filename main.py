from logic import get_video_info
import tkinter as tk
from tkinter import ttk
from logic import run_download
import threading

# def download_video():
#     link = link_entry.get()
#     status_label.config(text="Downloading.....", fg="blue")
#     root.update_idletasks()

#     result_message = run_download(link)
#     status_label.config(text=result_message, fg="green" if "Success" in result_message else "red")

def on_link_change(*args):
    url = url_var.get()
    if "youtube.com" in url or "youtube.be" in url:
        title_label.config(text="Fetching title....", fg="blue")
        root.update()

        title = get_video_info(url)
        title_label.config(text=title, fg="green")

def update_progress(d):
    """Updates the progress bar based on the download status."""
    if d['status'] == 'downloading':
        # yt-dlp provides a string like ' 55.2%', we convert to float
        p = d.get('_percent_str', '0%').replace('%', '')
        progress_bar['value'] = float(p)
        root.update_idletasks()
    if d['status'] == 'finished':
        progress_bar['value'] = 100
        status_label.config(text="Download Complete!", fg="green")

def start_download():
    url = url_var.get()
    if not url:
        status_label.config(text="Paste a link first!", fg="red")
        return

    status_label.config(text="Starting download...", fg="blue")
    progress_bar['value'] = 0
    
    
    download_thread = threading.Thread(target=run_download, args=(url, update_progress))
    download_thread.start()
    
root = tk.Tk()
root.title("Simple yt downloader")
root.geometry("450x300")

url_var = tk.StringVar()
url_var.trace_add("write", on_link_change)

tk.Label(root, text="Paste Link:").pack(pady=5)
link_entry = tk.Entry(root, textvariable=url_var, width=50)
link_entry.pack(pady=5)

# Label for the Video Name
title_label = tk.Label(root, text="", font=("Arial", 10, "italic"), wraplength=400)
title_label.pack(pady=5)

# Progress Bar
progress_bar = ttk.Progressbar(root, orient="horizontal", length=300, mode="determinate")
progress_bar.pack(pady=10)

tk.Button(root, text="Download", command=start_download, bg="red", fg="white").pack(pady=10)

status_label = tk.Label(root, text="")
status_label.pack()

root.mainloop()