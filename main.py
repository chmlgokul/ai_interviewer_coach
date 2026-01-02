from question_engine import get_question
from speech_to_text import record_answer
from analyzer import analyze_answer
from voice_engine import speak
from followup_engine import generate_followup
import time
from datetime import datetime

# CONFIG

KEYWORDS = {
    "hr": ["strength", "weakness", "experience"],
    "python": ["numpy", "array", "performance", "nan"],
    "ml": ["overfitting", "bias", "variance"]
}

ROUNDS = [
    ("HR Round", "hr"),
    ("Python Round", "python"),
    ("Machine Learning Round", "ml")
]

PASS_SCORE = 7
round_scores = {}

# CANDIDATE PROFILE

print("AI Interview Coach Started")

candidate_name = input("Enter candidate name: ")
role = input("Enter role applying for: ")

speak(f"Welcome {candidate_name}.")
speak(f"You are applying for the role of {role}.")
speak("The interview process will start now.")

# INTERVIEW PROCESS

for round_name, category in ROUNDS:

    speak(f"{round_name} is starting now.")
    time.sleep(1)

    question = get_question(category)
    print(f"\n{round_name}")
    print("Question:", question)

    speak(f"Here is your interview question. {question}")
    time.sleep(2)

    # Main Answer
    answer = record_answer(timeout=15, phrase_time_limit=60)
    analysis = analyze_answer(answer, KEYWORDS.get(category, []))

    score = analysis["final_score"]
    round_scores[round_name] = score

    print("Score:", score, "/10")
    print("Feedback:", analysis["feedback"])

    speak(f"Your score is {score} out of ten.")
    speak(analysis["feedback"])

    # Follow-up if needed
    followup_keywords = generate_followup(analysis["missing_keywords"])

    if followup_keywords:
        speak("You missed some important topics.")
        speak("The missing topics are.")

        for kw in followup_keywords:
            speak(kw)
            time.sleep(0.5)

        speak("Please explain these in detail.")
        followup_answer = record_answer(timeout=20, phrase_time_limit=70)

        followup_analysis = analyze_answer(
            followup_answer,
            KEYWORDS.get(category, [])
        )

        score = followup_analysis["final_score"]
        round_scores[round_name] = score

        speak(f"After follow up, your score is {score} out of ten.")

    # Pass / Fail decision
    if score < PASS_SCORE:
        speak(
            f"You did not clear the {round_name}. "
            f"The interview process ends here."
        )
        break
    else:
        speak(f"Congratulations. You passed the {round_name}.")

# FINAL EVALUATION

speak("Interview completed. Here is your overall performance.")

total_score = 0
for rnd, sc in round_scores.items():
    speak(f"{rnd} score is {sc} out of ten.")
    total_score += sc

overall_score = round(total_score / len(round_scores), 1)

speak(f"Your overall interview score is {overall_score} out of ten.")

final_result = "PASSED" if overall_score >= PASS_SCORE else "FAILED"

if final_result == "PASSED":
    speak("Excellent performance. You are interview ready.")
else:
    speak("You need more practice. Keep improving.")

# SAVE INTERVIEW REPORT

report_lines = []
report_lines.append(f"Candidate Name: {candidate_name}")
report_lines.append(f"Role Applied: {role}")
report_lines.append(f"Interview Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")

for rnd, sc in round_scores.items():
    report_lines.append(f"{rnd}: {sc} / 10")

report_lines.append(f"\nOverall Score: {overall_score} / 10")
report_lines.append(f"Final Result: {final_result}")

with open("interview_report.txt", "w") as f:
    f.write("\n".join(report_lines))

speak("Your interview report has been generated. Thank you.")
