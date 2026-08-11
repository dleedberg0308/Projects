# Author: Derek Leedberg
# This is a launcher tool for Odysseus tool
# This script, when run, automatically runs the docker compose up 
# command for Pewdiepie's Oddyseus AI workspace. It also automatically opens Ollama
# and Docker Desktop, and opens a chrome window directly to localhost7000. That window
# is monitored, and when closed, the docker compose down command and closes Ollama and Docker Desktop.

# IF YOU WANT TO USE THIS
# Change the paths on lines 54-58 to your own file locations.


import os
import subprocess
import time
import psutil
import urllib.request
import urllib.error
import shutil


def wait_for_odysseus(url="http://localhost:7000", timeout=60, interval=1):

    start = time.time()
    while time.time() - start < timeout:
        try:
            with urllib.request.urlopen(url, timeout=2) as resp:
                if resp.status < 500:
                    return True
        except (urllib.error.URLError, ConnectionError, TimeoutError):
            pass
        time.sleep(interval)
    return False


def is_main_chrome_running(chrome_profile):
    for process in psutil.process_iter(["name", "cmdline"]):
        try:
            name = process.info["name"]
            cmdline = process.info["cmdline"]
            if not name or name.lower() != "chrome.exe" or not cmdline:
                continue

            has_profile = any(chrome_profile.lower() in arg.lower() for arg in cmdline)
            is_helper_process = any(arg.lower().startswith("--type=") for arg in cmdline)

            if has_profile and not is_helper_process:
                return True
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue
    return False


def main():
    odysseus_dir = r"C:\Users\gents\odysseus"

    docker_desktop = r"C:\Users\gents\AppData\Local\Programs\DockerDesktop\Docker Desktop.exe"
    ollama_path = r"C:\Users\gents\AppData\Local\Programs\Ollama\ollama.exe"
    chrome_path = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
    chrome_profile = os.path.join(os.path.expandvars("%LocalAppData%"), "OdysseusChrome")


    #If PATH is missing:
    missing = []
    if not docker_desktop:
        missing.append("Docker Desktop")
    if not ollama_path:
        missing.append("Ollama")
    if not chrome_path:
        missing.append("Chrome")

    if missing:
        print(f"Could not find on PATH: {', '.join(missing)}")
        print("Make sure these are installed and added to PATH, or hardcode their paths.")
        return

# Starting Commands

    # Starting Docker Desktop
    subprocess.Popen(docker_desktop)

    # Starting Ollama
    subprocess.Popen(ollama_path, creationflags=subprocess.CREATE_NO_WINDOW)

    # Wait for Ollama and Docker Desktop to open
    time.sleep(5)

    # Start Odysseus
    subprocess.run("docker compose up -d", shell=True, cwd=odysseus_dir)

    # Wait until Odysseus is actually responding before opening Chrome
    print("Waiting for Odysseus to become ready...")
    ready = wait_for_odysseus("http://localhost:7000", timeout=60, interval=1)
    if not ready:
        print("Warning: Odysseus did not respond within timeout, opening anyway...")

    # Open Odysseus Tab
    subprocess.Popen([
        chrome_path, f"--user-data-dir={chrome_profile}", "--new-window",
        "--disable-background-mode", "--disable-background-networking",
        "--disable-gpu", "http://localhost:7000",])

    # Give Chrome a moment to actually launch before we start monitoring it
    time.sleep(3)

# Ending Commands

    # Monitor chrome till closed
    while is_main_chrome_running(chrome_profile):
        time.sleep(3)

    # Shutting off docker compose
    subprocess.run("docker compose down", shell=True, cwd=odysseus_dir)

    # Closing Ollama
    for proc in psutil.process_iter(["name"]):
        try:
            if proc.info["name"] and "ollama" in proc.info["name"].lower():
                proc.kill()
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue

    # Closing Docker Desktop
    subprocess.run(["taskkill", "/F", "/IM", "Docker Desktop.exe"],
                    stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


if __name__ == '__main__':
    main()
