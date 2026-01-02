# AI Interview Coach

AI Interview Coach is a voice-enabled desktop application designed to simulate real interview experiences across multiple technical and non-technical rounds. The system conducts interactive interviews, listens to spoken answers, evaluates responses in real time, and provides structured feedback with scores — all through a natural voice conversation.

This project focuses on practical interview preparation by combining speech recognition, text-to-speech, and rule-based answer analysis into a portable Windows application.

---

## Overview

The application acts as an automated interviewer that guides candidates through multiple interview rounds. It asks questions verbally, listens to spoken answers, evaluates responses based on predefined criteria, and provides feedback with scores. Progression to the next round depends on performance in the current round, closely simulating a real interview process.

---

## Key Features

# Voice-Based Interaction
The interviewer speaks questions aloud and listens to spoken answers using a microphone.

# Multi-Round Interview Flow
- HR Round  
- Python Technical Round  
- Machine Learning Round  

Candidates progress only if they meet the minimum score in each round.

# Real-Time Answer Evaluation
Answers are analyzed for:
- Keyword coverage  
- Answer length  
- Clarity (filler word detection)

# Follow-Up Questions
If key topics are missed, the system automatically asks follow-up questions and re-evaluates performance.

# Graphical Desktop Interface (GUI)
Built using Tkinter for a clean and simple desktop experience.

# Text-to-Speech Feedback
Scores, feedback, and round transitions are spoken aloud to create a realistic interview environment.

# Portable Windows Application
Packaged as a portable `.exe` — no Python or dependencies required on the target machine.

---

## Technologies Used

- Python 3.11  
- Tkinter – Desktop GUI  
- SpeechRecognition – Voice input  
- PyAudio – Microphone handling  
- pyttsx3 – Text-to-Speech  
- PyInstaller – Portable EXE packaging  

---

## Project Architecture

AI_Interview_Coach/
│
├── main_gui.py
├── question_engine.py
├── analyzer.py
├── speech_to_text.py
├── voice_engine.py
├── followup_engine.py
├── data/
│   └── questions.json

How to Run
Option 1: Portable EXE (Recommended)
Open the AI_Interview_Coach folder

Double-click AI_Interview_Coach.exe

Allow microphone permissions (first run)

Option 2: Source Code

pip install -r requirements.txt
python main_gui.py

Why This Project

This project was built to:

Practice real interview scenarios

Improve spoken technical communication

Demonstrate end-to-end software development

Combine AI concepts with practical usability

Showcase deployment of a real desktop application

Author
Gokulakkannan
Aspiring AI Developer, Data Science Enthusiast
Built with a focus on learning, realism, and real-world deployment. 
