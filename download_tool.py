import urllib.request
import os
import ssl

# Bypass SSL context issues just in case
ssl._create_default_https_context = ssl._create_unverified_context

# Use Nightly Builds Repo for 2026+ versions (Wheel)
url = "https://github.com/yt-dlp/yt-dlp-nightly-builds/releases/latest/download/yt_dlp-nightly-py3-none-any.whl"
filename = "yt_dlp_nightly.whl"

print(f"Downloading nightly wheel from {url}...")
try:
    urllib.request.urlretrieve(url, filename)
    print("Download complete.")
    if os.path.exists(filename):
        print(f"File verified at: {os.path.abspath(filename)}")
        print(f"Size: {os.path.getsize(filename)} bytes")
    else:
        print("Error: File not found after download.")
except Exception as e:
    print(f"Failed to download: {e}")
