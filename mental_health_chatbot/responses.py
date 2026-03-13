def get_response(level):
    if level == "HIGH":
        return (
            "I notice high stress. Please take a short break, try deep breathing, "
            "and consider talking to a trusted person.\n\n"
            "Helpline Info:\n"
            "📞 AASRA: 91-9820466726\n"
            "📞 Kiran (Govt): 1800-599-0019"
        )

    elif level == "MILD":
        return (
            "It seems like mild stress.\n"
            "✔ Try Pomodoro study technique\n"
            "✔ Make a small to-do list\n"
            "✔ Take 5-minute breaks"
        )

    else:
        return (
            "You seem fine 🙂\n"
            "Keep maintaining a healthy study routine and balance."
        )