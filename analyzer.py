FILLER_WORDS = ["um", "uh", "aa", "ah", "like"]

def analyze_answer(answer_text, keywords=None):
    result = {
        "final_score": 0,
        "matched_keywords": [],
        "missing_keywords": keywords or [],
        "feedback": ""
    }

    if not answer_text.strip():
        result["feedback"] = "No clear answer detected."
        return result

    text = answer_text.lower()
    words = text.split()

    matched = []
    missing = []

    for kw in keywords or []:
        if kw in text:
            matched.append(kw)
        else:
            missing.append(kw)

    length_score = min(10, int(len(words) / 20 * 10))
    keyword_score = int(len(matched) / len(keywords) * 10) if keywords else 5

    final_score = int((length_score + keyword_score) / 2)

    feedback = []
    if missing:
        feedback.append(f"You missed key points like {', '.join(missing)}.")
    else:
        feedback.append("Good answer.")

    result.update({
        "final_score": final_score,
        "matched_keywords": matched,
        "missing_keywords": missing,
        "feedback": " ".join(feedback)
    })

    return result
