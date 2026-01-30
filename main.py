# Display welcome messages to the player
print("Welcome to the Quiz Game!") 
print("Answer questions correctly to earn points.")
print("Good luck!\n")

# A list that stores all quiz questions
# Each question is a dictionary with the question,
# multiple choice options, and the correct answer
questions = [
    {
        "question": "What is the capital of Nigeria? ",
        "options": {
            "A": "Lagos",
            "B": "Oyo",
            "C": "Abuja",
            "D": "Ogun"
        },
        "answer": "C"
    },
    {
        "question": "Are all cats wild animals? ",
        "options" : {
            "A": "not sure",
            "B": "yes",
            "C": "maybe",
            "D": "No"
        },
        "answer": "D"
    },
    {
        "question": "What is the full meaning of CPU? ",
        "options": {
            "A": "Company Processing unit",
            "B": "Not sure",
            "C": "Computer package unit",
            "D": "Computer processing unit"
        },
        "answer": "D"
    },
    {
        "question": "What is 2 + 2? ",
        "options": {
            "A": "7",
            "B": "4",
            "C": "2",
            "D": "None of the above"
        },
        "answer": "B"
    }
]

# Variable to keep track of the user's score
score = 0

# Loop through each question in the questions list
for q in questions:
    # Print the question
    print(q["question"])
    
    # Print all the answer options for the question
    for key, value in q["options"].items():
        print(f"{key}. {value}")
    
    # Ask the user for their answer and convert it to uppercase
    user_answer = input("Your answer (A/B/C/D): ").upper()

    # Check if the user's answer is correct
    if user_answer == q["answer"]:
        print("Correct!\n")
        score += 1  # Increase score by 1
    else:
        # Get the correct answer option text
        correct_option = q["options"][q["answer"]]
        print(f"Wrong! The correct answer is {q['answer']}. {correct_option}\n")

# Print final results after all questions are answered
print("Quiz completed!")
print(f"Your final score is {score} out of {len(questions)}")




