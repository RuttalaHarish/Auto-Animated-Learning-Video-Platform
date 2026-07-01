from gtts import gTTS
import os
import subprocess
import json
import concurrent.futures


def get_audio_duration(file_path):
    """
    Uses ffprobe to get exact duration of audio file.
    """
    result = subprocess.run(
        [
            "ffprobe",
            "-v", "error",
            "-show_entries", "format=duration",
            "-of", "json",
            file_path
        ],
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT
    )

    data = json.loads(result.stdout)
    return float(data["format"]["duration"])


# --- Animation Timing Constants (must match generate_manim_script.py) ---
TITLE_INTRO_TIME = 1.0
TITLE_OUTRO_TIME = 1.8

CONTENT_INTRO_TIME = 2.8
CONTENT_INTER_TIME = 1.2 # Time for bullets to reveal before narration starts
CONTENT_OUTRO_TIME = 1.3 # bar + fadeout

BULLET_GAP_TIME = 1.0 # Gap between points in narration

def add_silence(input_wav, output_wav, start_silence=0, end_silence=0):
    """
    Adds silence to the beginning and end of a wav file using ffmpeg.
    """
    if start_silence == 0 and end_silence == 0:
        if input_wav != output_wav:
            os.rename(input_wav, output_wav)
        return

    filter_str = ""
    if start_silence > 0:
        filter_str += f"aevalsrc=0:d={start_silence}[s1];"
    if end_silence > 0:
        filter_str += f"aevalsrc=0:d={end_silence}[s2];"
    
    concat_inputs = ""
    if start_silence > 0: concat_inputs += "[s1]"
    concat_inputs += "[0:a]"
    if end_silence > 0: concat_inputs += "[s2]"
    
    n = 1 + (1 if start_silence > 0 else 0) + (1 if end_silence > 0 else 0)
    filter_str += f"{concat_inputs}concat=n={n}:v=0:a=1[aout]"
    
    subprocess.run([
        "ffmpeg", "-y",
        "-i", input_wav,
        "-filter_complex", filter_str,
        "-map", "[aout]",
        output_wav
    ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

def generate_scene_narration(scenes, output_dir="audio_scenes"):
    os.makedirs(output_dir, exist_ok=True)

    def process_title_scene(idx, scene):
        narration_text = f"Today's topic is {scene['text']}, in the subject of {scene['heading']}."
        temp_wav = os.path.join(output_dir, f"scene_{idx}_title_temp.wav")
        final_wav = os.path.join(output_dir, f"scene_{idx}_title.wav")
        mp3_path = os.path.join(output_dir, f"scene_{idx}_title.mp3")
        
        gTTS(text=narration_text, lang='en').save(mp3_path)
        subprocess.run(["ffmpeg", "-y", "-i", mp3_path, temp_wav], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        add_silence(temp_wav, final_wav, start_silence=TITLE_INTRO_TIME, end_silence=TITLE_OUTRO_TIME)
        
        scene["audio_duration"] = get_audio_duration(final_wav)
        scene["audio_path"] = final_wav

    def process_content_heading(idx, scene):
        heading_lower = scene['heading'].lower()
        if any(kw in heading_lower for kw in ["introduction", "intro", "overview", "welcome"]):
            prefix = "First, let's look at the"
        elif any(kw in heading_lower for kw in ["core", "concept", "detail", "explanation"]):
            prefix = "Moving on to the"
        elif any(kw in heading_lower for kw in ["example", "real", "application", "practical"]):
            prefix = "Here are some"
        elif any(kw in heading_lower for kw in ["summary", "conclusion", "takeaway", "recap"]):
            prefix = "Finally, in"
        else:
            prefix = ""

        heading_text = f"{prefix} {scene['heading']}." if prefix else f"{scene['heading']}."
        h_temp = os.path.join(output_dir, f"scene_{idx}_heading_temp.wav")
        h_mp3 = os.path.join(output_dir, f"scene_{idx}_heading.mp3")
        h_final = os.path.join(output_dir, f"scene_{idx}_heading.wav")
        
        gTTS(text=heading_text, lang='en').save(h_mp3)
        subprocess.run(["ffmpeg", "-y", "-i", h_mp3, h_temp], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        add_silence(h_temp, h_final, start_silence=CONTENT_INTRO_TIME)
        
        scene["audio_duration_heading"] = get_audio_duration(h_final)
        scene["audio_path_heading"] = h_final

    def process_bullet(idx, b_idx, b_text, bullet_files):
        b_mp3 = os.path.join(output_dir, f"scene_{idx}_b_{b_idx}.mp3")
        b_wav = os.path.join(output_dir, f"scene_{idx}_b_{b_idx}.wav")
        b_silence_wav = os.path.join(output_dir, f"scene_{idx}_b_{b_idx}_s.wav")
        
        gTTS(text=b_text, lang='en').save(b_mp3)
        subprocess.run(["ffmpeg", "-y", "-i", b_mp3, b_wav], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        add_silence(b_wav, b_silence_wav, end_silence=BULLET_GAP_TIME)
        bullet_files[b_idx] = b_silence_wav

    with concurrent.futures.ThreadPoolExecutor(max_workers=10) as executor:
        futures = []
        for idx, scene in enumerate(scenes):
            if scene.get("type") == "title":
                futures.append(executor.submit(process_title_scene, idx, scene))
            else:
                futures.append(executor.submit(process_content_heading, idx, scene))
                if "bullets" in scene and scene["bullets"]:
                    bullet_files = [None] * len(scene["bullets"])
                    for b_idx, b_text in enumerate(scene["bullets"]):
                        futures.append(executor.submit(process_bullet, idx, b_idx, b_text, bullet_files))
                    scene["bullet_files_list"] = bullet_files

        print(f"   (Fetching {len(futures)} narration segments in parallel...)")
        concurrent.futures.wait(futures)
        print("   (Audio segments fetched successfully.)")

    # Secondary pass to concatenate bullets (ffmpeg concat is fast, but must be sequential per scene)
    for idx, scene in enumerate(scenes):
        if scene.get("type") != "title" and "bullets" in scene and scene["bullets"]:
            bullet_files = scene.get("bullet_files_list", [])
            b_final = os.path.join(output_dir, f"scene_{idx}_bullets.wav")
            b_temp_concat = os.path.join(output_dir, f"scene_{idx}_bullets_temp.wav")
            
            with open(os.path.join(output_dir, f"bullet_list_{idx}.txt"), "w") as f:
                for b_file in bullet_files:
                    if b_file: f.write(f"file '{os.path.abspath(b_file)}'\n")
            
            subprocess.run([
                "ffmpeg", "-y", "-f", "concat", "-safe", "0", 
                "-i", os.path.join(output_dir, f"bullet_list_{idx}.txt"), 
                "-c", "copy", b_temp_concat
            ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            
            add_silence(b_temp_concat, b_final, start_silence=CONTENT_INTER_TIME, end_silence=CONTENT_OUTRO_TIME)
            scene["audio_duration_bullets"] = get_audio_duration(b_final)
            scene["audio_path_bullets"] = b_final
            scene["audio_duration"] = scene["audio_duration_heading"] + scene["audio_duration_bullets"]
        elif scene.get("type") != "title":
            scene["audio_duration_bullets"] = 0
            scene["audio_path_bullets"] = ""
            scene["audio_duration"] = scene["audio_duration_heading"]

    return scenes
