user_memory = {}

def get_user_memory(user_id: str) -> str:
    return user_memory.get(user_id, "")

def update_user_memory(user_id: str, new_info: str):
    existing = user_memory.get(user_id, "")
    combined = existing + " " + new_info

    # keep memory size controlled
    user_memory[user_id] = combined[-1200:]
