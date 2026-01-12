from app.gemini import call_gemini
from app.tone import detect_tone
from app.memory import get_user_memory, update_user_memory
from app.prompt import build_prompt

def chat(user_id: str, message: str) -> str:


    user_profile = {
        "name": "Friend",
        "preferences": "casual chats, emotional support"
    }


    memory = get_user_memory(user_id)


    tone = detect_tone(message)


    prompt = build_prompt(
        user_profile=user_profile,
        memory=memory,
        tone=tone,
        user_message=message
    )


    reply = call_gemini(prompt)


    update_user_memory(user_id, message)

    return reply
