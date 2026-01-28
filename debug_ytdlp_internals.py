import sys
import shutil
import subprocess
import os

print(f"Python: {sys.executable}")
print(f"PATH from os.environ: {os.environ.get('PATH')}")

node_candidate = shutil.which('node')
print(f"shutil.which('node'): {node_candidate}")

if node_candidate:
    try:
        ver = subprocess.check_output([node_candidate, '--version'], shell=True)
        print(f"Node raw output (with shell=True): {ver}")
        ver_direct = subprocess.check_output([node_candidate, '--version'])
        print(f"Node raw output (no shell): {ver_direct}")
    except Exception as e:
        print(f"Error running node: {e}")

try:
    import yt_dlp.utils
    print("yt_dlp imported.")
    
    # Try to emulate what yt-dlp does. 
    # It might use get_executable_path or similar.
    # Note: Internal APIs vary, so we just try to find node using its logic if exposed,
    # or just trust the shutil.which check above.
    
except ImportError:
    print("yt_dlp not installed")
