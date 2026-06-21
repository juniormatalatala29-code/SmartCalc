[app]
title = SmartCalc
package.name = smartcalc
package.domain = org.smartcalc

source.dir = .
source.include_exts = py,png,jpg,kv

version = 1.0

requirements = python3,kivy,plyer

orientation = portrait
fullscreen = 0

# Android config
android.api = 33
android.minapi = 21
android.ndk = 25b

# Architectures (IMPORTANT: pas d'espaces inutiles)
android.archs = arm64-v8a,armeabi-v7a

# Permissions (utile si TTS / audio)
android.permissions = INTERNET

# Build performance
log_level = 2
warn_on_root = 1

# Fix important pour CI
android.accept_sdk_license = True
