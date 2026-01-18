def decide_response(transcript):
    if not transcript:
        return None  # Prefer silence

    transcript = transcript.lower()

    # Positive framing only
    if "broccoli" in transcript:
        return "Broccoli helps your body grow strong."

    if "hungry" in transcript:
        return "Listening to your body is important."

    # No judgement, no correction
    return None