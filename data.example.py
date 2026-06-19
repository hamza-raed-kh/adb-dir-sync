# data.example.py
# Copy this file to data.py and replace the paths with your own local/remote directories.

# Roots are the parent directories where the data is on both devices.
# First is the path on your device, and second is path on your Android.
# Android path always starts with "/sdcard/"
ROOTS: tuple[str, str] = ("Path/To/PC/Root", "/sdcard/Path/To/Android/Root")

# Format: "key": ("laptop/path", "android/path")
PATHS: dict[str, tuple[str, str]] = {}