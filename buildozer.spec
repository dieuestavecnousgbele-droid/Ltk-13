[app]
# (str) Title of your application
title = Mister-Flasheur IA Player

# (str) Package name
package.name = misterflasheur

# (str) Package domain (needed for android packaging)
package.domain = org.emmato

# (str) Source code where the main.py live
source.dir = .

# (list) Source files to include (let empty to include all the files)
source.include_exts = py,png,jpg,kv,atlas

# (str) Application version
version = 0.1

# (list) Application requirements
# Added ffpyplayer for multi-format support (FLAC, M4A, WAV, MP3)
requirements = python3,kivy==2.3.0,kivymd==1.1.1,pillow,ffpyplayer

# (str) Supported orientations
orientation = portrait

# (list) Permissions
# Necessary permissions for media scanning on Android 13+
android.permissions = READ_EXTERNAL_STORAGE, WRITE_EXTERNAL_STORAGE, RECORD_AUDIO, READ_MEDIA_AUDIO

# (int) Target Android API
android.api = 33

# (int) Minimum API supported
android.minapi = 21

# (bool) Android accept SDK license
android.accept_sdk_license = True

# (list) The Android archs to build for
android.archs = arm64-v8a, armeabi-v7a

# (bool) Fullscreen mode
fullscreen = 0
