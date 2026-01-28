import os
import sys
import subprocess
import urllib.request
import zipfile
import shutil
import ssl

# Ensure SSL context for downloading
ssl._create_default_https_context = ssl._create_unverified_context

FFMPEG_URL = "https://www.gyan.dev/ffmpeg/builds/ffmpeg-release-essentials.zip"
FFMPEG_DIR = "ffmpeg"
REQUIREMENTS_FILE = "requirements.txt"

def install_requirements():
    if os.path.exists(REQUIREMENTS_FILE):
        print(f"Installing dependencies from {REQUIREMENTS_FILE}...")
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", REQUIREMENTS_FILE])
            print("Dependencies installed successfully.")
        except subprocess.CalledProcessError as e:
            print(f"Error installing dependencies: {e}")
            sys.exit(1)
    else:
        print(f"Warning: {REQUIREMENTS_FILE} not found. Skipping pip install.")

def setup_ffmpeg():
    if os.path.exists(FFMPEG_DIR):
        # Basic check to see if it looks populated
        if os.path.exists(os.path.join(FFMPEG_DIR, "bin", "ffmpeg.exe")):
            print("FFmpeg appears to be already installed locally.")
            return

    print("Downloading FFmpeg...")
    zip_path = "ffmpeg.zip"
    try:
        urllib.request.urlretrieve(FFMPEG_URL, zip_path)
    except Exception as e:
        print(f"Failed to download FFmpeg: {e}")
        sys.exit(1)

    print("Extracting FFmpeg...")
    try:
        with zipfile.ZipFile(zip_path, 'r') as zip_ref:
            zip_ref.extractall(".")
            
        # Rename the extracted folder (it usually has a long name like ffmpeg-6.0-essentials_build)
        extracted_dirs = [d for d in os.listdir(".") if os.path.isdir(d) and "ffmpeg" in d.lower() and "essentials" in d.lower()]
        
        if extracted_dirs:
            # Pick the most likely one (should be only one)
            latest_dir = extracted_dirs[0]
            if os.path.exists(FFMPEG_DIR):
                 shutil.rmtree(FFMPEG_DIR)
            os.rename(latest_dir, FFMPEG_DIR)
            print(f"FFmpeg setup complete. Located in {os.path.abspath(FFMPEG_DIR)}")
        else:
            print("Error: Could not find extracted FFmpeg folder to rename.")
            
    except Exception as e:
        print(f"Error during extraction: {e}")
    finally:
        if os.path.exists(zip_path):
            os.remove(zip_path)

if __name__ == "__main__":
    print("--- Environment Setup Script ---")
    install_requirements()
    setup_ffmpeg()
    print("\nSetup finished! You can now run 'python downloader.py'")
