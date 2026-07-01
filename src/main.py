import sys
try:
    from script_generator import generate_lesson
    from scene_planner import build_scene_plan
    from scene_narration_generator import generate_scene_narration
    from generate_manim_script import generate_manim_script
    from render_video import render_video, export_video
except ImportError:
    from src.script_generator import generate_lesson
    from src.scene_planner import build_scene_plan
    from src.scene_narration_generator import generate_scene_narration
    from src.generate_manim_script import generate_manim_script
    from src.render_video import render_video, export_video

VALID_SUBJECTS = [
    "Physics", "Chemistry", "Biology", "Mathematics", 
    "English", "History", "Geography", "Economics", "Computer Science", 
    "Civics", "Environmental Science"
]

def calculate_total_audio_duration(scenes):
    return sum(scene["audio_duration"] for scene in scenes)


def generate_video(subject, topic, duration):
    # Check if subject is valid (case-insensitive)
    valid_subject = next((s for s in VALID_SUBJECTS if s.lower() == subject.lower()), None)
    
    if not valid_subject:
        raise ValueError(f"Invalid subject. Supported subjects are: {', '.join(VALID_SUBJECTS)}")

    total_seconds = duration * 60

    print("\n📝 Generating Lesson...")
    lesson = generate_lesson(valid_subject, topic, total_seconds)

    print("🎬 Planning Scenes...")
    scenes = build_scene_plan(lesson, valid_subject, topic)

    print("🎙️ Generating Narration...")
    generate_scene_narration(scenes)

    # 🔥 Check total audio duration
    current_duration = calculate_total_audio_duration(scenes)
    print(f"Current Estimated Video Duration: {round(current_duration, 2)} seconds")
    print(f"Target Duration: {total_seconds} seconds")

    # 🔥 Strict Duration Rule: Range [Target, Target + 30s]
    max_allowed = total_seconds + 30
    
    # CASE 1: Lesson is too short (less than target)
    if current_duration < total_seconds:
        print(f"Lesson is shorter than target ({round(current_duration, 2)}s < {total_seconds}s). Adding specialized recap...")
        extra_section = {
            "type": "content",
            "heading": "Final Summary",
            "bullets": [
                f"We have covered the essentials of {topic}.",
                f"This understanding is crucial in {valid_subject}.",
                "Review these points to master the concept.",
                "Thank you for joining this learning session."
            ],
            "text": f"In conclusion, we have covered the essentials of {topic}. This understanding is crucial in {valid_subject}. Review these points to master the concept. Thank you for joining this learning session.",
            "audio_duration_heading": None,
            "audio_duration_bullets": None,
            "audio_duration": None
        }
        scenes.append(extra_section)
        # Re-generate narration for the new section
        generate_scene_narration(scenes)
        current_duration = calculate_total_audio_duration(scenes)
        print(f"Updated Video Duration (after padding): {round(current_duration, 2)} seconds")

    # CASE 2: Lesson is too long (exceeds target + 30s)
    if current_duration > max_allowed:
        print(f"Lesson exceeds max limit ({round(current_duration, 2)}s > {max_allowed}s). Trimming sections...")
        
        while current_duration > max_allowed and len(scenes) > 2:
            # Try to preserve title (idx 0) and Summary (if it exists at the end)
            last_idx = len(scenes) - 1
            if scenes[last_idx].get("heading", "").lower() in ["summary", "conclusion", "recap", "final summary", "review"]:
                if len(scenes) > 3: # Keep Title, at least one Content, and Summary
                    scenes.pop(last_idx - 1) # Remove the one before summary
                else:
                    break # Cannot trim more without losing core structure
            else:
                scenes.pop(last_idx)
            
            current_duration = calculate_total_audio_duration(scenes)
        
        print(f"Updated Video Duration (after trimming): {round(current_duration, 2)} seconds")

    # Collect ALL valid audio paths for final concatenation
    all_audio_paths = []
    for scene in scenes:
        if scene.get("type") == "title":
            if scene.get("audio_path"):
                all_audio_paths.append(scene["audio_path"])
        else:
            if scene.get("audio_path_heading"):
                all_audio_paths.append(scene["audio_path_heading"])
            if scene.get("audio_path_bullets"):
                all_audio_paths.append(scene["audio_path_bullets"])

    print("🎥 Generating Manim Script...")
    manim_file = generate_manim_script(scenes)

    print("🎞️ Rendering Final Video...")
    final_video = render_video(manim_file, all_audio_paths)

    print("\n✅ FINAL VIDEO CREATED:", final_video)
    
    return final_video


def main():
    while True:
        subject_raw = input("Enter Subject: ").strip()
        # Case-insensitive but exact match check
        valid_subject = next((s for s in VALID_SUBJECTS if s.lower() == subject_raw.lower()), None)
        if valid_subject:
            subject_raw = valid_subject
            break
        else:
            print(f"\n❌ ERROR: Invalid subject '{subject_raw}'.")
            print(f"Please enter one of the following exact subjects:")
            print(f"------------------------------------------------")
            print(", ".join(VALID_SUBJECTS))
            print(f"------------------------------------------------\n")

    topic = input("Enter Topic: ").strip()
    
    try:
        duration_raw = input("Enter Duration (in minutes): ").strip()
        duration = int(duration_raw)
    except ValueError:
        print("\n⚠️ invalid duration. Please enter a whole number (e.g., 2).")
        sys.exit(1)

    try:
        final_video = generate_video(subject_raw, topic, duration)
        
        # 📥 Download Option
        download = input("\nDo you want to download the video to your local system? (y/n): ").strip().lower()
        if download == 'y':
            export_video(final_video, topic, subject_raw)
            
    except ValueError as e:
        print(f"\n⚠️ {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
