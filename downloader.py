import sys
import os
import shutil
import subprocess

# Try to import yt_dlp library (installed via pip/wheel)
try:
    import yt_dlp
except ImportError:
    print("CRITICAL ERROR: 'yt_dlp' module not found!")
    print("Please run: pip install yt_dlp_nightly.whl")
    sys.exit(1)

def download_video(url, cookies_file=None, progress_hook=None):
    """
    Downloads a video from YouTube using the yt_dlp Python library.
    """
    
    # 1. ENVIRONMENT CHECK
    # We rely on the system Node.js being in the PATH.
    try:
        subprocess.run(['node', '-v'], check=True, capture_output=True)
        print("System Node.js detected.")
    except Exception:
        print("WARNING: Node.js not found in PATH. YouTube 'n-challenge' might fail.")


    # Dynamic FFmpeg lookup
    ffmpeg_bin = os.path.join(os.getcwd(), 'ffmpeg', 'bin')
    if os.path.isdir(ffmpeg_bin):
            ffmpeg_path = ffmpeg_bin
    else:
            ffmpeg_path = 'ffmpeg' # Fallback to system PATH

    # 2. CONFIGURE yt-dlp
    ydl_opts = {
        'format': 'bestvideo+bestaudio/best',
        'merge_output_format': 'mp4',
        'ignoreerrors': False,
        'verbose': True,
        'ffmpeg_location': ffmpeg_path,
        # Explicitly enable Node.js (and deno if available) using correct dict format
        'js_runtimes': {
            'node': {},
            'deno': {},
        },
        # Allow fetching remote challenge solvers (fixes 'Remote component challenge solver script was skipped' warning)
        # Warning from logs: "Ignoring unsupported remote component(s): node, ejs. Supported remote components: ejs:github, ejs:npm."
        'remote_components': {'ejs:github'},
        # 'noplaylist': True, # We handle playlist templates below
    }

    if progress_hook:
        ydl_opts['progress_hooks'] = [progress_hook]

    # Handling Cookies
    if cookies_file:
        browsers = ['chrome', 'firefox', 'opera', 'edge', 'brave', 'safari', 'chromium']
        if cookies_file.lower() in browsers:
            print(f"Using cookies from browser: {cookies_file}")
            ydl_opts['cookiesfrombrowser'] = (cookies_file, None, None, None)
        elif os.path.exists(cookies_file):
            print(f"Using cookies file: {cookies_file}")
            ydl_opts['cookiefile'] = cookies_file
        else:
            print(f"Warning: Cookies file '{cookies_file}' missing. Authentication may fail.")

    # Output Template Handling
    if 'list=' in url:
        print("Playlist detected! Organizing output...")
        ydl_opts['outtmpl'] = '%(playlist_title)s/%(playlist_index)s - %(title)s.%(ext)s'
    else:
        ydl_opts['outtmpl'] = '%(title)s.%(ext)s'

    # 3. RUN DOWNLOAD
    print("\n--- Starting Download (via yt_dlp lib) ---")
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            # ydl.cache.remove() # Optional: Clear cache if needed
            ydl.download([url])
        print("\nDownload process finished.")
    except Exception as e:
        print(f"\nCRITICAL DOWNLOAD ERROR: {e}")
        raise e # Re-raise for GUI handling

if __name__ == "__main__":
    print("--- YouTube High Quality Downloader (Python Module) ---")
    
    # Get URL
    if len(sys.argv) > 1:
        video_url = sys.argv[1]
    else:
        video_url = input("Enter the YouTube video URL: ").strip()

    # Get Cookies
    cookies_path = None
    if len(sys.argv) > 2:
        cookies_path = sys.argv[2]
    else:
        if os.path.exists("cookies.txt"):
            cookies_path = "cookies.txt"
        else:
             use = input("Cookies file path (optional, press Enter to skip): ").strip()
             if use:
                 cookies_path = use.strip('"\'')

    if video_url:
        download_video(video_url, cookies_path)
    else:
        print("No URL provided.")
