import os
import sys
import shutil

# Add src to the path so internal imports within main.py resolve correctly
sys.path.append(os.path.abspath('src'))

import webbrowser

from flask import Flask, render_template, request, jsonify
try:
    from main import generate_video, VALID_SUBJECTS
except ImportError:
    from src.main import generate_video, VALID_SUBJECTS

app = Flask(__name__)

def open_browser():
    if not os.environ.get("WERKZEUG_RUN_MAIN"):
        webbrowser.open_new("http://127.0.0.1:5001")

os.makedirs("static", exist_ok=True)

@app.route("/")
def index():
    return render_template("index.html", subjects=VALID_SUBJECTS)

@app.route("/generate-video", methods=["POST"])
def api_generate_video():
    data = request.json
    subject = data.get("subject")
    topic = data.get("topic")
    
    try:
        duration = int(data.get("duration", 1))
    except ValueError:
        return jsonify({"error": "Invalid duration"}), 400

    if not subject or not topic:
        return jsonify({"error": "Missing subject or topic"}), 400

    # Set an environment variable so render_video.py knows NOT to pop up the local media player
    os.environ["FLASK_UI_MODE"] = "1"
    
    try:
        print(f"\n[Flask UI] Proceeding to generate video for: {subject} - {topic} ({duration}m)")
        
        # Call the refactored function
        generate_video(subject, topic, duration)
        
        if os.path.exists("final_video.mp4"):
            shutil.copy("final_video.mp4", "static/final_video.mp4")
        if os.path.exists("final_narration.wav"):
            shutil.copy("final_narration.wav", "static/final_narration.wav")
        
        return jsonify({
            "video_url": "/video",
            "audio_url": "/static/final_narration.wav"
        })
    except ValueError as e:
        print(f"Validation Error: {e}")
        return jsonify({"error": str(e)}), 400
    except Exception as e:
        import traceback
        error_msg = traceback.format_exc()
        print(f"🔥 CRITICAL ERROR during generation:\n{error_msg}")
        return jsonify({"error": "An internal error occurred during video production.", "details": str(e)}), 500

import re
from flask import Response

@app.route("/video")
def serve_video():
    video_path = "static/final_video.mp4"
    if not os.path.exists(video_path):
        return "Video not found", 404
        
    size = os.path.getsize(video_path)
    range_header = request.headers.get("Range", None)
    
    if not range_header:
        from flask import send_from_directory
        return send_from_directory("static", "final_video.mp4")
        
    byte1, byte2 = 0, None
    match = re.search(r"bytes=(\d+)-(\d*)", range_header)
    if match:
        groups = match.groups()
        if groups[0]:
            byte1 = int(groups[0])
        if groups[1]:
            byte2 = int(groups[1])
            
    if byte2 is None:
        byte2 = size - 1
        
    length = byte2 - byte1 + 1
    
    with open(video_path, "rb") as f:
        f.seek(byte1)
        data = f.read(length)
        
    rv = Response(data, 206, mimetype="video/mp4", content_type="video/mp4")
    rv.headers.add("Content-Range", f"bytes {byte1}-{byte2}/{size}")
    rv.headers.add("Accept-Ranges", "bytes")
    rv.headers.add("Content-Length", str(length))
    return rv

if __name__ == "__main__":
    print("\n🌐 Flask UI starting at http://127.0.0.1:5001\n")
    open_browser()
    # Disable reloader because Manim creates many files in media/ which can trigger a restart
    app.run(debug=True, port=5001, use_reloader=False)
