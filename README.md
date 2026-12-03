# PathuBuddy — Beyond Sight, Towards Safety
### AI Voice Assistant + Smart Blind Navigation + Personal Safety System

[![Python 3.11](https://img.shields.io/badge/Python-3.11-blue.svg)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.110+-009688.svg)](https://fastapi.tiangolo.com/)
[![React 19](https://img.shields.io/badge/React-19.3-61DAFB.svg)](https://react.dev/)
[![TypeScript](https://img.shields.io/badge/TypeScript-5.0+-3178C6.svg)](https://www.typescriptlang.org/)
[![Tailwind CSS](https://img.shields.io/badge/TailwindCSS-3.4+-38B2AC.svg)](https://tailwindcss.com/)
[![Tests](https://img.shields.io/badge/Pytest-11%20Passed%20(100%25)-brightgreen.svg)]()

---

## 🌟 Overview

**PathuBuddy** is a voice-first accessibility platform designed specifically for visually impaired and blind users. It bridges conversational AI and physical assistive hardware into an integrated navigation and safety system.

The system combines:
1. **Conversational AI Voice Assistant** (like ChatGPT Voice Mode) with natural speech recognition, dynamic AI reasoning, context retention for follow-up questions, and Text-To-Speech (TTS).
2. **Multilingual Interaction** supporting **English**, **Tamil (தமிழ்)**, and **Malayalam (മലയാളം)**.
3. **Smart Blind Stick Hardware Bridge** connecting an ESP32 microcontroller with front obstacle ultrasonic sensors, downward pothole/drop sensors, GPS, and an SOS button.
4. **Real-Time Obstacle & Pothole/Drop Detection** with autonomous local fallback and audio/tactile buzzer/vibration alerts.
5. **GPS Location & Hazard Memory** recording potholes, curbs, and road drops within a 20-metre warning radius using the Haversine formula and duplicate alert suppression.
6. **Camera-Based Traffic Signal Assistant** using real computer vision to inspect pedestrian traffic lights with mandatory safety cross checks.
7. **Emergency Contacts & Priority SOS** with one-tap location sharing, phone dialer integration, and practice drill test mode.
8. **Central Voice Alert Priority System** to ensure urgent safety warnings interrupt general conversational speech without delay.

---

## 🚀 Quick Start Guide

### Prerequisites
- **Node.js** v18+ and **npm**
- **Python** 3.10+ (Python 3.11 recommended)
- A modern web browser with Web Speech API support (Google Chrome, Microsoft Edge, or Safari)

---

### Step 1: Backend Setup

1. Open PowerShell / Terminal in the project root:
   ```powershell
   cd c:\Users\dell\Desktop\naviguardAI
   ```

2. Activate the Python virtual environment:
   ```powershell
   # Windows PowerShell
   backend\venv\Scripts\Activate.ps1
   ```

3. Configure Environment Variables:
   Copy `.env.example` to `backend/.env` (already done by default):
   ```powershell
   Copy-Item .env.example backend\.env
   ```
   Add your Gemini or OpenAI API Key in `backend/.env`:
   ```env
   AI_PROVIDER=gemini
   GEMINI_API_KEY=your_actual_gemini_api_key_here
   GEMINI_MODEL=gemini-1.5-flash
   ```
   *(If no API key is set, the application continues to run in offline/safety mode and clearly informs the user aloud).*

4. Run the Backend Server:
   ```powershell
   backend\venv\Scripts\python.exe backend\run.py
   ```
   The backend starts at **http://localhost:8000** (Interactive API docs at **http://localhost:8000/docs**).

---

### Step 2: Frontend Setup

1. In a second terminal, navigate to `frontend`:
   ```powershell
   cd c:\Users\dell\Desktop\naviguardAI\frontend
   ```

2. Start the Vite development server:
   ```powershell
   npm run dev
   ```
   Open **http://localhost:5173** in your browser.

---

## 🎙️ Core Features & Workflows

### 1. AI Voice Assistant Workflow
- **Activate Mic**: Tap the central circular button or press **Spacebar / M**.
- **Speak Naturally**: Ask any question in English, Tamil, or Malayalam (e.g. *"What is artificial intelligence?"* or *"செயற்கை நுண்ணறிவு என்றால் என்ன?"*).
- **Dynamic AI Response**: The backend feeds conversation context to Google Gemini / OpenAI / Groq and returns a spoken response.
- **Continuous Conversation**: In hands-free mode, the assistant listens for follow-up questions automatically after finishing speech.
- **Barge-in Support**: Pressing the mic or speaking immediately silences the assistant.

### 2. Supported Natural Voice Commands
| Voice Command | Action |
| :--- | :--- |
| *"Change language to Tamil"* / *"தமிழுக்கு மாற்று"* | Switches recognition and response to Tamil |
| *"Change language to Malayalam"* / *"മലയാളത്തിലേക്ക് മാറ്റുക"* | Switches to Malayalam |
| *"Change language to English"* | Switches back to English |
| *"Repeat the answer"* / *"மீண்டும் சொல்"* | Replays the last spoken answer |
| *"Stop speaking"* / *"பேச்சை நிறுத்து"* | Silences active voice response |
| *"Clear conversation"* | Wipes session history and resets topic |
| *"Where am I?"* / *"நான் எங்கே இருக்கிறேன்"* | Speaks current GPS coordinates and reverse geocoded street name |
| *"Save a pothole here"* | Records current GPS coordinates as a pothole hazard |
| *"Activate SOS"* / *"அவசர உதவி"* | Triggers emergency SOS alert and opens contact dialer |

### 3. Voice Alert Priority System
To prevent alerts from speaking over one another, all audio passes through the **Voice Alert Manager**:
1. **Priority 1: Emergency SOS** (Highest priority — interrupts all speech)
2. **Priority 2: Immediate Obstacle Alert** (Stick sensor &lt; 80cm or ground drop)
3. **Priority 3: Nearby Saved Hazard Alert** (Within 20m of saved pothole/drop)
4. **Priority 4: Traffic Signal Status** (Camera signal guidance)
5. **Priority 5: Navigation Updates** (Turn & location announcements)
6. **Priority 6: General AI Assistant Responses** (Conversational knowledge)

---

## 🦯 Smart Blind Stick Hardware Setup

Detailed pinouts and schematics are located in [`hardware/wiring_diagram.md`](./hardware/wiring_diagram.md).

### Components:
- **ESP32 Dev Board**
- **Front HC-SR04**: Detects forward obstacles (Trigger GPIO 5, Echo GPIO 18).
- **Downward HC-SR04**: Detects curbs/potholes mounted at 45° (Trigger GPIO 19, Echo GPIO 21).
- **NEO-6M GPS**: HardwareSerial2 (RX GPIO 16, TX GPIO 17).
- **Buzzer & Vibration Motor**: Autonomous audio-tactile alert on GPIO 22 & 23.
- **SOS Button**: Active-low tactile switch on GPIO 4.

### Flashing Firmware:
1. Open [`hardware/esp32_firmware/naviguard_stick.ino`](./hardware/esp32_firmware/naviguard_stick.ino) in Arduino IDE.
2. Enter your WiFi SSID, Password, and your computer's IP address.
3. Select board `ESP32 Dev Module` and flash.

### Built-in Sensor Simulator:
If physical hardware is not yet plugged in, PathuBuddy includes an interactive **Sensor Simulator** directly on the web dashboard. Slide the Front Distance slider under 80cm or Ground Distance slider over 35cm to hear the live speech alert and observe priority interruption!

---

## 🚦 Camera Traffic Signal Assistant

- Uses a dedicated computer vision pipeline (`backend/app/services/traffic_detector.py`) analyzing hue, saturation, circular clustering, and luminance.
- Identifies **Red**, **Yellow**, and **Green** pedestrian fixtures with confidence scoring and ambient noise rejection.
- **MANDATORY SAFETY SAFEGUARD**: The system explicitly instructs the user:
  > *"CRITICAL SAFETY NOTICE: Never cross the road solely based on camera recognition. Camera cannot detect oncoming traffic. Always listen for traffic sounds and confirm crossing safety."*

---

## 🧪 Automated Test Suite

Run the full pytest test suite:
```powershell
backend\venv\Scripts\pytest.exe -v backend\tests
```

**Results (11/11 Passed):**
- `test_voice_command_parsing` (English, Tamil, Malayalam) — **PASSED**
- `test_multilingual_phrases` — **PASSED**
- `test_haversine_distance` — **PASSED**
- `test_hazard_proximity_and_suppression` — **PASSED**
- `test_traffic_signal_detection` (Red, Green, Yellow, Diffuse, Safety notice) — **PASSED**
- `test_emergency_sos_dispatch` (Live dialer and test mode) — **PASSED**
- `test_api_health_endpoint` — **PASSED**
- `test_api_voice_chat_unconfigured_key_notice` — **PASSED**
- `test_api_voice_command_change_language` — **PASSED**
- `test_api_hazards_crud` — **PASSED**
- `test_api_hardware_telemetry_evaluation` — **PASSED**

---

## 🌐 Browser Compatibility Notes

| Feature | Chrome / Edge | Safari | Firefox |
| :--- | :--- | :--- | :--- |
| **Web Speech Recognition** | Supported (`webkitSpeechRecognition`) | Supported (iOS 14.5+) | Requires polyfill / typed input fallback |
| **Web Speech Synthesis (TTS)** | Full support | Full support | Full support |
| **Camera Access (WebRTC)** | Full support | Full support | Full support |
| **GPS Geolocation** | Full support (HTTPS/localhost) | Full support | Full support |

---

## 📋 Implementation Status

| Feature | Status | Notes |
| :--- | :--- | :--- |
| **Conversational AI Voice Assistant** | **COMPLETED** | Google Gemini / OpenAI / Groq / Ollama + context retention |
| **Multilingual Voice Support** | **COMPLETED** | English, Tamil, Malayalam recognition & speech synthesis |
| **Priority Voice Alert System** | **COMPLETED** | 6-tier priority hierarchy with lower-priority interruption |
| **Smart Blind Stick Hardware Bridge** | **COMPLETED** | ESP32 C++ firmware, WebSocket streaming & Simulator |
| **Obstacle & Drop Detection** | **COMPLETED** | Threshold-based real-time analysis + debouncing |
| **GPS & Hazard Memory** | **COMPLETED** | Haversine formula, 20m warning radius, duplicate suppression |
| **Camera Traffic Signal Assistant** | **COMPLETED** | Computer vision fixture analysis + mandatory safety notice |
| **Emergency SOS & Contacts** | **COMPLETED** | Up to 10 contacts, priority dialer, location SMS, test drill |
| **High Contrast & Accessibility** | **COMPLETED** | Dark, Light, High-Contrast modes, large text, screen-reader semantics |
