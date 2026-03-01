import json
import random
import time
import hashlib

# Load subjects
with open("subjects.json", "r", encoding="utf-8") as f:
    subjects = json.load(f)

# Load used memory
try:
    with open("used_questions.json", "r") as f:
        used = json.load(f)
except:
    used = []

random.seed(time.time())

def generate_mcq(subject, chapter):
    options = [
        "Statement A is correct",
        "Statement B is correct",
        "Both A and B are correct",
        "None of the above"
    ]
    correct = random.choice(["A","B","C","D"])
    return f"""[MCQ]
Subject: {subject}
Chapter: {chapter}
Q. Choose the correct option regarding {chapter}:
A) {options[0]}
B) {options[1]}
C) {options[2]}
D) {options[3]}
Answer: {correct}
"""

def generate_short(subject, chapter):
    return f"""[Short – 2 Marks]
Subject: {subject}
Chapter: {chapter}
Q. Write a short note on {chapter}.
"""

def generate_long(subject, chapter):
    return f"""[Long – 5/8 Marks]
Subject: {subject}
Chapter: {chapter}
Q. Discuss in detail the concept of {chapter} with suitable examples.
"""

def generate_mixed():
    subject = random.choice(list(subjects.keys()))
    chapter = random.choice(subjects[subject])

    question_block = f"\n🔥 BOARD STYLE QUESTION 🔥\n\nSubject: {subject}\nChapter: {chapter}\n\n"

    question_block += generate_mcq(subject, chapter)
    question_block += generate_short(subject, chapter)
    question_block += generate_long(subject, chapter)

    return question_block

def unique_question():
    while True:
        q = generate_mixed()
        q_hash = hashlib.md5(q.encode()).hexdigest()

        if q_hash not in used:
            used.append(q_hash)
            with open("used_questions.json", "w") as f:
                json.dump(used, f, indent=2)
            return q

question = unique_question()

print(question)