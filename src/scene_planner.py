def build_scene_plan(lesson, subject, topic):
    """
    Converts structured lesson into animation-ready scene definitions.
    Duration will be assigned later based on real audio length.
    """

    scenes = []

    # 1. Initial Topic Scene
    scenes.append({
        "type": "title",
        "heading": subject,
        "text": topic,
        "audio_duration": None
    })

    for section in lesson.get("sections", []):
        scenes.append({
            "type": "content",
            "heading": section.get("heading", ""),
            "bullets": section.get("bullets", []),
            "text": "\n".join(section.get("bullets", [])),
            "audio_duration_heading": None,
            "audio_duration_bullets": None,
            "audio_duration": None
        })

    return scenes
