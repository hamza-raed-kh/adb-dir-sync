# ADB Dir Sync

A lightweight, cross-platform Python CLI tool to push and pull directories between your computer and Android device using ADB.

## Features

- Cross-Platform (except iOS)
- Syncs only the exact directories you define.
- You control when to `push` to your phone or `pull` to your PC.
- Runs locally on a computer. No third-party apps required on your phone.

## Prerequisites

1. Python 3.9+ installed.
2. ADB installed and accessible in your system's PATH.
3. An Android device with Developer Options and USB or Wireless Debugging enabled.
4. The device must be connected and authorized to your PC via USB or Wireless ADB.

## Setup & Installation

1. Clone the repository:

    ```bash
    git clone https://github.com/hamza-raed-kh/adb-dir-sync.git
    cd adb-dir-sync
    ```

2. Create your configuration file:

    Copy the example template to create your live configuration:
    
    ```bash
    cp data.example.py data.py
    ```

3. Configure your paths:
    
    Open `data.py` and map your root directories and target folders.

    *Note: Android paths must always begin with `/sdcard/`.
    Python*

    ```py
    # data.py

    # Roots are the parent directories where the data is on both devices.
    # First is the path on your device, and second is path on your Android.
    # Android path always starts with "/sdcard/"
    ROOTS: tuple[str, str] = ("Path/To/PC/Root", "/sdcard/Path/To/Android/Root")

    PATHS: dict[str, tuple[str, str]] = {
        "music": ("Path/to/Music", "Music"),
        "videos": ("Path/to/Videos", "Videos"),
    }
    ```

## Usage

Run the script by passing the exact action and target you want to sync.

**Syntax:**
```bash
python main.py <action> <target>
```

- `action`: Either `push` (Computer to Phone) or `pull` (Phone to Computer).
- `target`: The key you defined in your `data.py` file (e.g., `music`, `videos`).

**Examples:**

```bash
# Send your music library to your phone
python main.py push music

# Send your videos from your phone to your PC
python main.py pull videos
```

## Compiling to a Standalone Binary (Optional)

If you prefer to run this as a standalone executable (so you don't need to invoke `python` every time), you can compile it using PyInstaller.

```bash
pip install pyinstaller
pyinstaller --onefile main.py
```

*Note: To create a Linux binary, you must run PyInstaller on Linux. To create a Windows `.exe`, you must run it on Windows.*