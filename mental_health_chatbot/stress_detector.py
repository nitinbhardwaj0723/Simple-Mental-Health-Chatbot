stress_words = {
    "mild": ["tired", "pressure", "worried", "confused"],
    "high": ["stress", "depressed", "anxious", "panic", "hopeless"]
}

def detect_stress(text):
    text = text.lower()
    score = 0

    for word in stress_words["mild"]:
        if word in text:
            score += 1

    for word in stress_words["high"]:
        if word in text:
            score += 2

    if score >= 3:
        return "HIGH"
    elif score >= 1:
        return "MILD"
    else:
        return "NORMAL"