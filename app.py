import os
from dotenv import load_dotenv
from groq import Groq

# Load API key
load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

role = input("Enter the job role: ")

prompt = f"""
You are an expert technical interviewer.

Generate exactly 5 interview questions for the role of {role}.

Include:
1. Basic question
2. Intermediate question
3. Technical question
4. Scenario-based question
5. HR/Behavioral question

Number the questions.
"""

response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[
        {"role": "system", "content": "You are an AI Interviewer."},
        {"role": "user", "content": prompt},
    ],
)

questions = response.choices[0].message.content

print("\n===== Interview Questions =====\n")
print(questions)

print("\n===== Start Interview =====\n")

question_list = questions.split("\n")

answers = []

question_number = 1

for line in question_list:
    line = line.strip()

    if line.startswith("1.") or line.startswith("2.") or line.startswith("3.") or line.startswith("4.") or line.startswith("5."):
        print(f"\n{line}")
        answer = input("Your Answer: ")
        answers.append(answer)
        question_number += 1

print("\n===== Evaluation =====\n")

evaluation_prompt = f"""
You are an expert interview evaluator.

Job Role: {role}

Interview Questions:
{questions}

Candidate Answers:
"""

for i in range(5):
    evaluation_prompt += f"\nQuestion {i+1} Answer:\n{answers[i]}\n"

evaluation_prompt += """

Evaluate each answer.

For every answer provide:
- Score (0-10)
- Feedback

Finally provide:
- Overall Score (out of 50)
- Strengths
- Weaknesses
- Suggestions for Improvement
"""

evaluation = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[
        {"role": "system", "content": "You are an expert technical interviewer."},
        {"role": "user", "content": evaluation_prompt},
    ],
)

print(evaluation.choices[0].message.content)

with open("interview_transcript.txt", "w", encoding="utf-8") as file:
    file.write(f"Job Role: {role}\n\n")
    file.write("===== Interview Questions =====\n")
    file.write(questions)
    file.write("\n\n===== Candidate Answers =====\n")

    for i, answer in enumerate(answers, start=1):
        file.write(f"\nQuestion {i} Answer:\n{answer}\n")

    file.write("\n===== Evaluation =====\n")
    file.write(evaluation.choices[0].message.content)

print("\nInterview transcript saved as interview_transcript.txt")