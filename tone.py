def detect_tone(message: str) -> str:
    msg = message.lower()

    if any(word in msg for word in ["sad", "stressed", "down", "tired", "depressed"]):
        return "empathetic and supportive"

    if any(word in msg for word in ["roast", "joke", "funny", "play"]):
        return "playful and light-hearted"

    return "friendly and natural"
