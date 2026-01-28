import os
import sys
import shutil
import subprocess

# 1. Force PATH update FIRST
print("--- PRE-CHECK ---")
node_path = shutil.which('node') or shutil.which('node.exe')
if not node_path:
    print("Node not found in initial PATH. Searching default locations...")
    default_node = r"C:\Program Files\nodejs\node.exe"
    if os.path.exists(default_node):
        print(f"Found at {default_node}")
        os.environ['PATH'] = os.path.dirname(default_node) + os.pathsep + os.environ['PATH']
        node_path = default_node
    else:
        print("CRITICAL: Node.js binary NOT found anywhere standard.")
else:
    print(f"Node found at: {node_path}")

# 2. Verify Execution
print("\n--- EXECUTION CHECK ---")
if node_path:
    try:
        ver = subprocess.check_output([node_path, '-v'], stderr=subprocess.STDOUT)
        print(f"Node Version: {ver.decode().strip()}")
    except Exception as e:
        print(f"CRITICAL: Found node but failed to run it: {e}")

# 3. Import yt-dlp AFTER path update and check its internals
print("\n--- YT-DLP CHECK ---")
try:
    import yt_dlp
    from yt_dlp.utils import get_exe_version
    print(f"yt-dlp version: {yt_dlp.version.__version__}")
    
    # Check if yt-dlp can see it now
    print("Checking yt-dlp detection...")
    # Simulate what yt-dlp does for "node"
    # It usually uses get_exe_version or similar logic
    
    # We can try to use the internal helper if accessible, or just run a dummy extract
    # But simpler: let's verify if 'node' is now in shutil.which for this process
    print(f"shutil.which('node') reports: {shutil.which('node')}")
    
except ImportError:
    print("yt-dlp not installed")
except Exception as e:
    print(f"Error checking yt-dlp: {e}")
