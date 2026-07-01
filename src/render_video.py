import os
import subprocess
import shutil
from datetime import datetime


def export_video(source_path, topic, subject):
    """
    Copies final video to user's Downloads folder with a descriptive name.
    """
    downloads_dir = os.path.expanduser("~/Downloads")
    if not os.path.exists(downloads_dir):
        # Fallback to current directory if Downloads doesn't exist (unlikely on Mac)
        downloads_dir = "."

    # Create descriptive filename: Topic_Subject_YYYYMMDD_HHMMSS.mp4
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    
    # Sanitize topic and subject for filenames (replace spaces with underscores)
    safe_topic = "".join(c for c in topic if c.isalnum() or c in (' ', '_')).strip().replace(' ', '_')
    safe_subject = "".join(c for c in subject if c.isalnum() or c in (' ', '_')).strip().replace(' ', '_')
    
    dest_filename = f"{safe_topic}_{safe_subject}_{timestamp}.mp4"
    dest_path = os.path.join(downloads_dir, dest_filename)

    try:
        shutil.copy(source_path, dest_path)
        print(f"\n🚀 VIDEO DOWNLOADED TO: {dest_path}")
        return dest_path
    except Exception as e:
        print(f"\n⚠️ Error downloading video: {e}")
        return None


def render_video(script_path, audio_files):
    """
    Renders Manim script,
    copies final video to project root,
    and generates final narration.wav
    """

    # 🔥 Render video
    subprocess.run([
        "manim",
        "-ql",
        "--frame_rate", "15",
        script_path,
        "AutoLearningVideo"
    ], check=True)

    base_name = os.path.splitext(os.path.basename(script_path))[0]

    video_path = os.path.join(
        "media",
        "videos",
        base_name,
        "480p15",
        "AutoLearningVideo.mp4"
    )

    # ✅ Copy video to root folder
    final_video_path = "final_video.mp4"
    shutil.copy(video_path, final_video_path)

    print("🎞️ Final video saved as:", final_video_path)

    # 🔥 Combine all audio files into one narration
    print("🎙️ Concatenating audio for final narration...")
    # Create file list for ffmpeg
    with open("audio_list.txt", "w") as f:
        for audio in audio_files:
            # Ensure absolute path
            abs_audio = os.path.abspath(audio)
            f.write(f"file '{abs_audio}'\n")

    subprocess.run([
        "ffmpeg",
        "-y",
        "-f", "concat",
        "-safe", "0",
        "-i", "audio_list.txt",
        "-c", "copy",
        "final_narration.wav"
    ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    print("🎙️ Final narration saved as: final_narration.wav")

    # 🚀 Automatically open the video (macOS) if NOT in Web UI Mode
    if not os.environ.get("FLASK_UI_MODE"):
        os.system(f"open {final_video_path}")

    return final_video_path