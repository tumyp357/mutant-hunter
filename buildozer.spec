[app]
title = Mutant Hunter
package.name = mutanthunter
package.domain = org.mutanthunter
source.dir = .
source.include_exts = py,png,jpg,kv,atlas,wav,json
version = 0.1
requirements = python3,kivy==2.3.0
orientation = landscape
fullscreen = 1
android.permissions = WRITE_EXTERNAL_STORAGE,READ_EXTERNAL_STORAGE
android.archs = arm64-v8a

[buildozer]
log_level = 2
warn_on_root = 0
