# level_adapter.py placeholder
def adapt(text, level):
    if level == "Beginner":
        return f"🟢 Beginner Summary:\n{text[:300]}..." if len(text) > 300 else text
    elif level == "Intermediate":
        return f"🟡 Intermediate Summary:\n{text[:600]}..." if len(text) > 600 else text
    elif level == "Advanced":
        return f"🔴 Advanced Summary:\n{text}"
    else:
        return text