import time

# Quiz Questions
questions = [
    {
        "question": "1. What is the capital of Pakistan?",
        "options": ["A. Lahore", "B. Karachi", "C. Islamabad", "D. Peshawar"],
        "answer": "C"
    },
    {
        "question": "2. Which language is used for Data Science?",
        "options": ["A. Python", "B. HTML", "C. CSS", "D. SQL"],
        "answer": "A"
    },
    {
        "question": "3. What does CPU stand for?",
        "options": [
            "A. Central Process Unit",
            "B. Central Processing Unit",
            "C. Computer Processing Unit",
            "D. Control Processing Unit"
        ],
        "answer": "B"
    },
    {
        "question": "4. Which company developed Python?",
        "options": [
            "A. Microsoft",
            "B. Google",
            "C. Apple",
            "D. Python Software Foundation"
        ],
        "answer": "D"
    },
    {
        "question": "5. What is 10 + 20?",
        "options": ["A. 20", "B. 30", "C. 40", "D. 50"],
        "answer": "B"
    }
]

score = 0

print("=" * 50)
print("      ONLINE QUIZ SYSTEM")
print("=" * 50)

name = input("Enter Your Name: ")

print("\nQuiz Started...")
print("You have 60 seconds to complete the quiz.\n")

start_time = time.time()

for q in questions:

    elapsed_time = time.time() - start_time

    if elapsed_time > 60:
        print("\nTime is Up!")
        break

    print("\n" + q["question"])

    for option in q["options"]:
        print(option)

    user_answer = input("Enter Your Answer (A/B/C/D): ").upper()

    if user_answer == q["answer"]:
        score += 1

remaining_time = max(0, 60 - int(time.time() - start_time))

print("\n" + "=" * 50)
print("              QUIZ RESULT")
print("=" * 50)

total_questions = len(questions)
percentage = (score / total_questions) * 100

print(f"Student Name : {name}")
print(f"Total Questions : {total_questions}")
print(f"Correct Answers : {score}")
print(f"Wrong Answers : {total_questions - score}")
print(f"Percentage : {percentage:.2f}%")
print(f"Time Remaining : {remaining_time} Seconds")

if percentage >= 50:
    print("\nStatus : PASS")
else:
    print("\nStatus : FAIL")

print("\nThank You For Attempting The Quiz!")