# ✋ AirControl — Phone Camera Hand-Gesture PC Controller

Control **everything on your Windows PC** using hand gestures tracked in real time by your **Android phone's camera** — from silky-smooth cursor movement, clicks, drag & drop, 2D scrolling, and pinch zoom to volume, media playback, virtual desktops, window snapping, screenshots, voice typing, and remote keyboard/touchpad input.

![Platform](https://img.shields.io/badge/Windows-10%20%2F%2011-0ea5e9?style=flat-square)
![Android](https://img.shields.io/badge/Android-8.0%2B%20(API%2026%2B)-22c55e?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-a855f7?style=flat-square)

---

## ✨ Highlights

- **On-Device AI Hand Tracking (Android):** Runs Google MediaPipe Hand Landmarker (`hand_landmarker.task` bundled offline) directly on your phone GPU/CPU at 30–60 FPS and streams only lightweight 21-point coordinates over WebSocket — **<15ms over Wi-Fi** and **<5ms over USB**.
- **Wide Horizontal (Landscape) Mode:** Rotate your phone sideways (or tap the 1-tap Rotate button) for an ultra-wide 16:9 hand tracking area with a compact side control rail.
- **Silky-Smooth Precision Cursor:** 21-landmark jitter pre-filter + weighted pointer anchor + One-Euro adaptive filter + pre-pinch aim backtrack so clicks never drift off small buttons.
- **Zero-Confusion Click vs Drag:** Crisp pinch-and-release always clicks; drag engages only when holding a pinch and pulling (or long-hold).
- **3 Control Modes + Custom Keymap:** Switch seamlessly between **Pointer**, **Media**, and **System** modes with a 🤙 Shaka gesture, plus a full **PC Control Center Dashboard**, **Always-On-Top Floating HUD**, **System Tray**, and **Phone Remote Keyboard & Touchpad**.

---

## 📥 Download & Install (Recommended — GitHub Releases)

Download the latest installers from the **[Releases](../../releases)** page:

1. **Windows PC:** Download and run **`AirControl-PC-Setup-v1.0.0.exe`** (standalone Windows installer — no Python required!).
2. **Android Phone:** Download and install **`AirControl-Android-v1.0.0.apk`** on your Android phone (enable *Install unknown apps* if prompted).

### Connect Phone to PC
- **Wi-Fi (Easiest):** Connect both PC and phone to the same Wi-Fi → open **AirControl** on both → tap **Scan PC QR** on your phone and scan the QR code shown in the PC Dashboard (or tap your PC under *PCs on Same Wi-Fi*).
- **USB Cable (<5ms Zero Latency):** Plug in USB cable with *USB Debugging* enabled → click **Setup USB Tunnel (ADB)** in the PC Dashboard → tap **USB Cable** in the Android app.

---

## 🖐️ Hand Gesture Guide

### Universal Gestures (All Modes)
| Gesture | Action |
|---|---|
| **✊ Closed Fist** | **Clutch / Pause Cursor** (safely reposition your hand like lifting a mouse) |
| **🤙 Shaka Hold (0.4s)** | **Cycle Mode**: `POINTER` → `MEDIA` → `SYSTEM` → `POINTER` |
| **🙌 2nd Hand (Left Hand)** | Fist = Hold `Shift`, Index = Hold `Ctrl`, Peace = Hold `Alt`, Both Hands Pinch = **2-Hand Pinch Zoom** |

### Mode 1: 🖱️ POINTER Mode (Default)
| Gesture | PC Control |
|---|---|
| **☝️ Index Finger Up** | Smooth cursor movement |
| **🤏 Thumb + Index Pinch & Release** | **Left Click** (2x = **Double Click**) |
| **🤏 Thumb + Index Pinch Hold + Pull** | **Left Click & Drag** (release to drop) |
| **👌 Thumb + Middle Pinch** | **Right Click** |
| **💍 Thumb + Ring Pinch** | **Middle Click** (open/close browser tabs) |
| **✌️ Two Fingers Up + Move** | **Smooth 2D Scroll** (Vertical & Horizontal) |
| **🤙 Thumb + Pinky Pinch + Move** | **Zoom In / Out** (`Ctrl + Scroll`) |
| **🖐️ Open Palm (5 Fingers)** | **Hover Freeze** (steadies cursor in place) |
| **🤘 Rock-On Hold** | **Windows Voice Typing (`Win+H`)** *(customizable)* |

### Mode 2: 🎵 MEDIA & Presentation Mode
| Gesture | PC Control |
|---|---|
| **☝️ Index Up / Down** | **Smooth Volume Up / Down** |
| **🖐️ Open Palm Hold** | **Play / Pause** |
| **🤏 Thumb + Index Pinch** | **Mute / Unmute** |
| **✌️ Two-Finger Swipe Right / Left** | **Next / Previous Track (or Slide)** |
| **3️⃣ Three-Finger Swipe Right / Left** | **Seek Forward / Backward** |
| **🤘 Rock-On Hold** | **Toggle Fullscreen (`F`)** |

### Mode 3: 🪟 SYSTEM & Window Control Mode
| Gesture | PC Control |
|---|---|
| **🖐️ Open Palm Swipe Left / Right** | **Switch Virtual Desktops** (`Ctrl+Win+Left/Right`) |
| **✌️ Two-Finger Swipe Left / Right** | **Browser Back / Forward** (`Alt+Left/Right`) |
| **✌️ Two-Finger Swipe Up / Down** | **Task View (`Win+Tab`)** / **Show Desktop (`Win+D`)** |
| **3️⃣ Three-Finger Swipe L / R / U / D** | **Snap Left / Right / Maximize / Minimize** |
| **🤏 Pinch / Hold + Swipe** | **Switch Window (`Alt+Tab`)** / Interactive Picker |
| **👌 / 💍 / 🤙 Pinches** | **Copy (`Ctrl+C`)** / **Paste (`Ctrl+V`)** / **Undo (`Ctrl+Z`)** |
| **🤘 Rock-On Hold** | **Screenshot (`Win+Shift+S`)** |
| **4️⃣ Four Fingers Hold** | **Windows Voice Typing (`Win+H`)** |

---

## 🛠️ Build From Source

### Repository Structure
```text
├── pc-app/                    # Windows Python server, Win32 input engine, Dashboard UI, HUD & packaging
│   ├── aircontrol/            # Core modules (win32_input, gesture_engine, smoothing, server, hud, tray)
│   ├── web/                   # PC Control Center Dashboard + Mobile Web fallback
│   ├── packaging/             # PyInstaller + Inno Setup 6 Windows installer scripts
│   └── tests/                 # Automated pytest unit & regression tests
├── android-app/               # Native Kotlin + Jetpack Compose + CameraX + MediaPipe Android app
├── start-pc-app.bat           # Quick dev launcher for Windows PC app
└── LICENSE
```

### Run PC App from Source (Python 3.11+)
```powershell
cd pc-app
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py
```

### Run Automated Tests
```powershell
cd pc-app
.\.venv\Scripts\python.exe -m pytest -v
```

### Build Windows Setup Installer (`.exe`)
Requires PyInstaller + Inno Setup 6:
```powershell
.\pc-app\packaging\build-installer.ps1
```
Output: `releases/AirControl-PC-Setup-v1.0.0.exe`

### Build Android APK
Open `android-app/` in Android Studio or run:
```powershell
cd android-app
.\gradlew.bat assembleDebug
```
Output: `android-app/app/build/outputs/apk/debug/app-debug.apk`

---

## 📄 License

MIT License — see [LICENSE](LICENSE) for details.
