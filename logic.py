import yt_dlp

def run_download(link):
    try:
        ydl_opts = {
            'format': 'best',
            'outtmpl': '%(title)s.%(ext)s',
        }
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([link])
        return "Success: Video downloaded!"
    except Exception as e:
        return f"Error: {str(e)}"


def get_video_info(url):
    """Fetches just the title without downloading."""
    try:
        with yt_dlp.YoutubeDL({'quiet': True}) as ydl:
            info = ydl.extract_info(url, download=False)
            return info.get('title', 'Unknown Title')
    except Exception as e:
        return "Error fetching title."
def run_download(link, progress_hook):
    try:
        ydl_opts ={
            'format': "best", 
            'progress_hook': [progress_hook],
            'outtmpl': '%(title)s.%(ext)s',
        }
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([link])
        return "Success: Video downloaded!"
    except Exception as e:
        return f"Error: {str(e)}"