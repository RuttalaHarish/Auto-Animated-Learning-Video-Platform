# 🎞️ Auto Animated Learning Video Platform

A fully automated AI-powered system that generates cinematic educational videos from simple inputs like Subject, Topic, and Duration.

---

# 🚀 What This Project Does

This system takes:

* Subject
* Topic
* Duration (in minutes)

And automatically generates:

* Structured lesson content (using LLM)
* Narration audio
* Animated video using Manim
* Final video output synced with audio

---

# 🧠 How It Works (Pipeline)

User Input → LLM (Ollama) → Scene Planning → Narration → Audio (gTTS) → Animation (Manim) → Final Video

---

# 🛠️ Technologies Used

* Python 3.10+
* Ollama (LLM - llama3)
* Manim (Animation Engine)
* gTTS (Text-to-Speech)
* FFmpeg (Video Processing)
* Flask (Web UI)

---

# 📋 Prerequisites

## 1. Python

Install Python 3.10 or higher.

## 2. Install Ollama

Download from: [https://ollama.com](https://ollama.com)

After installing, run:

```
ollama pull llama3:latest
```

## 3. Install System Dependencies

### 🪟 Windows

```
choco install ffmpeg miktex sox.portable
```

### 🍎 macOS

```
brew install ffmpeg mactex sox
```

### 🐧 Linux (Ubuntu/Debian)

```
sudo apt update
sudo apt install ffmpeg texlive sox
```

---

# 📁 Project Structure

```
Video AI/
│
├── app.py
├── requirements.txt
├── README.md
│
├── templates/
│   └── index.html
│
├── src/
│   ├── main.py
│   ├── script_generator.py
│   ├── scene_planner.py
│   ├── scene_narration_generator.py
│   ├── generate_manim_script.py
│   ├── render_video.py
│
├── media/
├── audio_scenes/
```

---

# ⚙️ Setup Instructions

## Step 1: Open Project

Open project folder in VS Code:

File → Open Folder → Select "Video AI"

---

## Step 2: Create Virtual Environment

### Windows

```
python -m venv venv
venv\Scripts\activate
```

### macOS/Linux

```
python3 -m venv venv
source venv/bin/activate
```

---

## Step 3: Install Requirements

```
pip install -r requirements.txt
pip install flask manim
```

## Step 4: Configure Environment Variables (CRITICAL)
Create a file named .env in the root folder and add your configuration:

env
# Flask UI Settings
FLASK_PORT=5001
FLASK_DEBUG=True
# Azure Blob Storage
AZURE_CONTAINER_URL=your_azure_container_url
AZURE_SAS_TOKEN=your_sas_token
# AI Settings
OLLAMA_BASE_URL=http://localhost:11434/api/generate
AI_MODEL=llama3:8b

---

# 🚀 Running the Project (IMPORTANT)

## 🔥 You need TWO terminals

---

## 🧠 Terminal 1 (Start Ollama)

```
ollama run llama3:latest
```

Keep this running.

---

## 🌐 Terminal 2 (Run Web App)

Navigate to project folder:

```
cd "Video AI"
```

Activate environment (if not active):

```
venv\Scripts\activate   (Windows)
source venv/bin/activate (Linux/macOS)
```

Run:

```
python app.py
```

---

# 🌐 Open Web Interface

Open browser and go to:

```
http://localhost:5001
```

---

# 📝 How to Use

Enter:

* Subject → e.g., Mathematics
* Topic → e.g., Integers
* Duration → e.g., 3

Click **Generate Video**

---

# ⏳ What Happens Internally

1. Lesson is generated using LLM
2. Content is split into sections
3. Narration is generated
4. Audio is created
5. Manim generates animation
6. FFmpeg combines video + audio

---

# 📁 Output

Generated video will be saved in:

```
media/videos/
```

---

# 🎬 Expected Output

* A fully narrated animated video
* Duration close to user input (±10 seconds)
* Structured explanation with scenes

Example:

Input:

* Subject: Physics
* Topic: Force
* Duration: 3

Output:

* ~3 minute animated educational video

---

# ⚠️ Common Issues & Fixes

## ❌ Ollama not responding

Run:

```
ollama run llama3:latest
```

---

## ❌ FFmpeg not found

Check:

```
ffmpeg -version
```

---

## ❌ JSON errors

* Happens when LLM output is invalid
* Fixed with improved prompt and retries

---

## ❌ Timeout error

* Increased timeout to 300 seconds
* Reduced word load for stability

---

# 🧠 Key Features

* Dynamic duration control
* Structured JSON generation
* Retry mechanism for LLM failures
* Web-based UI
* Automated video generation

---

# 🚀 Future Improvements

* Add avatar using SadTalker
* Improve voice quality (Edge TTS / ElevenLabs)
* Scene-by-scene generation for speed
* Real-time video generation

---

# 💡 Final Note

This project demonstrates a complete AI pipeline combining:

* LLM
* Animation
* Audio synthesis
* Web UI

---

# 🎯 Conclusion

You can now:

* Run the project on Windows, macOS, and Linux
* Generate videos from simple inputs
* Extend it with advanced AI features

---

🔥 "Transforming knowledge into cinematic learning experiences." 🔥
