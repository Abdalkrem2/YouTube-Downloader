# YouTube High Quality Downloader


> [!IMPORTANT]
> **Cookies are often REQUIRED** (even for free videos) because YouTube blocks automated requests ("Sign in to confirm you’re not a bot"). 
> Please use the **"Select cookies.txt"** button in the app to avoid errors.

A simple Python tool to download YouTube videos in the highest available quality, with support for playlists and subscription-only content (using cookies).


## Quick Start

1.  **Install Python**: Ensure you have Python installed.
2.  **Automated Setup**:
    Run the setup script to install dependencies and download FFmpeg automatically:
    ```bash
    python setup_env.py
    ```

## Usage

### 1. Simple Download (GUI / Visual)
The easiest way to use the tool is via the simplified interface:
```bash
python gui_app.py
```
This will open a window where you can paste the URL, select cookies, and see the download progress.

### 2. Command Line (Advanced)
Run the script and paste the URL when prompted:
```bash
python downloader.py
```
Or pass the URL directly:
```bash
python downloader.py "YOUR_VIDEO_URL"
```

### 2. Authentication (For Premium / Age-Restricted Content)
To download videos that require login(e.g., Premium members-only videos or age-restricted content) you must provide a `cookies.txt` file.

**Step-by-Step Guide:**

1.  **Install a Cookie Export Extension**:
    - Install a browser extension that can export cookies in Netscape format (e.g., "Get cookies.txt LOCALLY").
2.  **Login to YouTube**:
    - Go to [YouTube.com](https://www.youtube.com) and ensure you are logged in.
3.  **Export Cookies**:
    - Click the extension icon and export your cookies.
    - Save the file as `cookies.txt`.
4.  **Place the File**:
    - Move your `cookies.txt` file into the **same folder** as this script (`downloader.py`).
5.  **Run the Downloader**:
    - The script will automatically detect `cookies.txt` and use it.
    ```bash
    python downloader.py "YOUR_VIDEO_URL"
    ```

### 3. Playlists
Simply provide a playlist URL. The tool will:
- Create a folder for the playlist.
- Download all videos in order.

**Resuming Downloads**:
If the download stops (e.g., internet disconnects), **just run the same command again**. 
The tool will automatically **skip** the videos that are already downloaded and continue.

## Troubleshooting

### "Sign in to confirm you’re not a bot"
If you see this error (even for free videos), YouTube is blocking your request because it suspects automation.
**Solution:** You MUST use the `cookies.txt` method (described in step 2 above). This proves to YouTube that you are a real logged-in user.
