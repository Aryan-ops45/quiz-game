


quiz = [
    {
        
        "question": "1. capital of india:",
        "options": ["A. Mumbai", "B. Delhi", "C. Kolkata", "D. Chennai"],
        "answer": "B"
    },
    {
        "question": "2. Which animal is known as the 'King of the Jungle'?",
        "options": ["A. Tiger", "B. Lion", "C. Elephant", "D. Bear"],
        "answer": "B"
    },
    {
        "question": "3. How many colours are there in a rainbow?",
        "options": ["A. 5", "B. 6", "C. 7", "D. 8"],
        "answer": "C"
    },
    {
        "question": "4. Which planet is known as the Red Planet?",
        "options": ["A. Earth", "B. Mars", "C. Jupiter", "D. Venus"],
        "answer": "B"
    },
    {
        "question": "5. What do bees make?",
        "options": ["A. Milk", "B. Honey", "C. Silk", "D. Bread"],
        "answer": "B"
    },
    {
        "question": "6. Which is the largest mammal?",
        "options": ["A. Elephant", "B. Blue Whale", "C. Giraffe", "D. Hippopotamus"],
        "answer": "B"
    },
    {
        "question": "7. How many days are there in a week?",
        "options": ["A. 5", "B. 6", "C. 7", "D. 8"],
        "answer": "C"
    },
    {
        "question": "8. Which shape has three sides?",
        "options": ["A. Square", "B. Triangle", "C. Rectangle", "D. Circle"],
        "answer": "B"
    },
    {
        "question": "9. Which festival is known as the festival of lights?",
        "options": ["A. Holi", "B. Diwali", "C. Eid", "D. Christmas"],
        "answer": "B"
    },
        {
            "question": "10. What is the colour of leaves?",
            "options": ["A. Red", "B. Blue", "C. Green", "D. Yellow"],
            "answer": "C"
        }
        
    ]
score = 0
user_answers = []

for q in quiz:
    print("\n" + q["question"])
    for option in q["options"]:
        print(option)
    
    user = input("Your answer (A/B/C/D): ").upper()
    user_answers.append(user)
    
    if user == q["answer"]:
        score += 1

# Show results
print("\n--- Quiz Completed! ---")
print(f"Your score: {score}/{len(quiz)}\n")

# Show all questions with correct answers
for i, q in enumerate(quiz):
    print(q["question"])
    print("Your answer:", user_answers[i])
    print("Correct answer:", q["answer"])
    print()
if score >= 8:
    print(" 7 croreeeeeeeeeeeeeeeeeeeeeeeeeeeeee")
