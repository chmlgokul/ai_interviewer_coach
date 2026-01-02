import tkinter as tk
from tkinter import messagebox
import threading
import time

from question_engine import get_question
from speech_to_text import record_answer
from analyzer import analyze_answer
from voice_engine import speak
from followup_engine import generate_followup

# -----------------------------
# CONFIG
# -----------------------------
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

# -----------------------------
# GUI APP
# -----------------------------
class InterviewApp:

    def __init__(self, root):
        self.root = root
        self.root.title("AI Interview Coach")
        self.root.geometry("600x420")

        self.round_index = 0
        self.round_scores = {}

        self.build_ui()

    def build_ui(self):
        tk.Label(self.root, text="AI Interview Coach", font=("Arial", 18, "bold")).pack(pady=10)

        tk.Label(self.root, text="Candidate Name").pack()
        self.name_entry = tk.Entry(self.root, width=40)
        self.name_entry.pack()

        tk.Label(self.root, text="Role Applying For").pack()
        self.role_entry = tk.Entry(self.root, width=40)
        self.role_entry.pack()

        self.start_btn = tk.Button(self.root, text="Start Interview", command=self.start_interview)
        self.start_btn.pack(pady=10)

        self.question_label = tk.Label(self.root, text="", wraplength=520, font=("Arial", 12))
        self.question_label.pack(pady=15)

        self.record_btn = tk.Button(self.root, text="Record Answer", state="disabled", command=self.record_answer_thread)
        self.record_btn.pack()

        self.status_label = tk.Label(self.root, text="", fg="blue")
        self.status_label.pack(pady=10)

    def start_interview(self):
        self.candidate = self.name_entry.get()
        self.role = self.role_entry.get()

        if not self.candidate or not self.role:
            messagebox.showerror("Error", "Enter candidate name and role")
            return

        speak(f"Welcome {self.candidate}. Applying for {self.role}. Interview is starting.")
        self.start_btn.config(state="disabled")
        self.next_round()

    def next_round(self):
        if self.round_index >= len(ROUNDS):
            self.finish_interview()
            return

        self.round_name, self.category = ROUNDS[self.round_index]
        speak(f"{self.round_name} is starting now.")

        self.question = get_question(self.category)
        self.question_label.config(text=f"{self.round_name}:\n{self.question}")
        speak(self.question)

        self.record_btn.config(state="normal")

    def record_answer_thread(self):
        threading.Thread(target=self.process_answer).start()

    def process_answer(self):
        self.record_btn.config(state="disabled")
        self.status_label.config(text="Listening...")

        answer = record_answer(timeout=15, phrase_time_limit=60)
        analysis = analyze_answer(answer, KEYWORDS[self.category])

        score = analysis["final_score"]
        self.round_scores[self.round_name] = score

        speak(f"Your score is {score} out of ten.")
        speak(analysis["feedback"])

        if score < PASS_SCORE:
            speak(f"You did not clear {self.round_name}. Interview ends.")
            messagebox.showinfo("Result", "Interview Ended")
            self.root.quit()
            return

        speak(f"You passed {self.round_name}.")
        self.round_index += 1
        time.sleep(1)
        self.next_round()

    def finish_interview(self):
        total = sum(self.round_scores.values())
        overall = round(total / len(self.round_scores), 1)

        speak(f"Interview completed. Overall score is {overall} out of ten.")

        messagebox.showinfo(
            "Final Result",
            f"Interview Completed\nOverall Score: {overall}/10"
        )

        self.root.quit()

# -----------------------------
# RUN APP
# -----------------------------
if __name__ == "__main__":
    root = tk.Tk()
    app = InterviewApp(root)
    root.mainloop()
