"""
Start Django server and open in Chrome browser
"""
import subprocess
import webbrowser
import time
import os

# Set the working directory
os.chdir(os.path.dirname(os.path.abspath(__file__)))

# Try to register Chrome browser
chrome_paths = [
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    os.path.expandvars(r"%LOCALAPPDATA%\Google\Chrome\Application\chrome.exe"),
]

chrome_path = None
for path in chrome_paths:
    if os.path.exists(path):
        chrome_path = path
        break

# Start Django server in background
print("Starting Django development server...")
server_process = subprocess.Popen(
    ["python", "manage.py", "runserver"],
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE
)

# Wait for server to start
time.sleep(2)

# Open browser
url = "http://127.0.0.1:8000"
if chrome_path:
    print(f"Opening Chrome at {url}")
    webbrowser.register('chrome', None, webbrowser.BackgroundBrowser(chrome_path))
    webbrowser.get('chrome').open(url)
else:
    print("Chrome not found. Opening in default browser...")
    webbrowser.open(url)

print("\nServer is running. Press Ctrl+C to stop.")

try:
    # Keep the script running
    server_process.wait()
except KeyboardInterrupt:
    print("\nShutting down server...")
    server_process.terminate()
