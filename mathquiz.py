import random
import time

print("=== Math Quiz ===\n")

# Question banks for different grade levels
grade_1_2 = [
    ("What is 2 + 3?", 5),
    ("What is 5 + 4?", 9),
    ("What is 7 + 2?", 9),
    ("What is 8 + 1?", 9),
    ("What is 3 + 6?", 9),
    ("What is 10 - 2?", 8),
    ("What is 9 - 3?", 6),
    ("What is 8 - 5?", 3),
    ("What is 7 - 4?", 3),
    ("What is 6 - 1?", 5),
    ("What is 1 + 1?", 2),
    ("What is 4 + 4?", 8),
    ("What is 5 + 5?", 10),
    ("What is 10 - 5?", 5),
    ("What is 10 - 3?", 7),
    ("What is 2 + 2?", 4),
    ("What is 6 + 3?", 9),
    ("What is 8 - 2?", 6),
    ("What is 9 - 1?", 8),
    ("What is 4 + 5?", 9),
    ("What is 3 + 3?", 6),
    ("What is 7 - 2?", 5),
    ("What is 10 - 7?", 3),
    ("What is 5 + 3?", 8),
    ("What is 6 - 4?", 2),
    ("What is 2 + 7?", 9),
    ("What is 8 - 3?", 5),
    ("What is 4 + 3?", 7),
    ("What is 9 - 5?", 4),
    ("What is 6 + 2?", 8),
    ("What is 10 - 4?", 6),
    ("What is 3 + 5?", 8),
    ("What is 7 - 3?", 4),
]

grade_3_5 = [
    ("What is 25 + 15?", 40),
    ("What is 100 - 30?", 70),
    ("What is 12 * 3?", 36),
    ("What is 24 / 4?", 6),
    ("What is 45 + 55?", 100),
    ("What is 99 - 20?", 79),
    ("What is 8 * 7?", 56),
    ("What is 36 / 6?", 6),
    ("What is 123 + 45?", 168),
    ("What is 200 - 85?", 115),
    ("What is 9 * 6?", 54),
    ("What is 48 / 8?", 6),
    ("What is 72 + 28?", 100),
    ("What is 150 - 50?", 100),
    ("What is 7 * 8?", 56),
    ("What is 56 / 7?", 8),
    ("What is 34 + 66?", 100),
    ("What is 100 - 45?", 55),
    ("What is 5 * 9?", 45),
    ("What is 32 / 4?", 8),
    ("What is 67 + 33?", 100),
    ("What is 120 - 70?", 50),
    ("What is 6 * 8?", 48),
    ("What is 40 / 5?", 8),
    ("What is 88 + 12?", 100),
    ("What is 200 - 100?", 100),
    ("What is 11 * 5?", 55),
    ("What is 63 / 9?", 7),
    ("What is 250 + 150?", 400),
    ("What is 300 - 120?", 180),
    ("What is 4 * 12?", 48),
    ("What is 72 / 8?", 9),
    ("What is 99 + 1?", 100),
    ("What is 500 - 250?", 250),
    ("What is 7 * 7?", 49),
    ("What is 81 / 9?", 9),
]

grade_6_7 = [
    ("What is 144 / 12?", 12),
    ("What is 15 * 15?", 225),
    ("What is 500 / 5?", 100),
    ("What is 32 * 4?", 128),
    ("What is 25 * 4?", 100),
    ("What is 200 - 99?", 101),
    ("What is 12 * 12?", 144),
    ("What is 77 - 22?", 55),
    ("What is 9 * 9?", 81),
    ("What is 1000 / 8?", 125),
    ("What is 456 + 234?", 690),
    ("What is 11 * 11?", 121),
    ("What is 999 - 1?", 998),
    ("What is 13 * 8?", 104),
    ("What is 360 / 6?", 60),
    ("What is 256 / 4?", 64),
    ("What is 1000 - 500?", 500),
    ("What is 21 * 3?", 63),
    ("What is 450 + 250?", 700),
    ("What is 1000 - 350?", 650),
    ("What is 16 * 5?", 80),
    ("What is 144 / 8?", 18),
    ("What is 625 / 25?", 25),
    ("What is 17 * 6?", 102),
    ("What is 20 * 20?", 400),
    ("What is 100 * 3?", 300),
    ("What is 2000 / 10?", 200),
    ("What is 888 - 123?", 765),
    ("What is 333 + 667?", 1000),
    ("What is 14 * 14?", 196),
    ("What is 1000 / 25?", 40),
    ("What is 50 * 6?", 300),
    ("What is 100 - 47?", 53),
    ("What is 50 * 3?", 150),
    ("What is 99 * 2?", 198),
]

grade_8 = [
    ("What is 99**2?", 9801),
    ("What is 2**10?", 1024),
    ("What is 3**4?", 81),
    ("What is 999 + 999?", 1998),
    ("What is 123 * 8?", 984),
    ("What is 1000 - 1?", 999),
    ("What is 50**2?", 2500),
    ("What is 25**2?", 625),
    ("What is 144 / 12?", 12),
    ("What is 200 * 5?", 1000),
    ("What is 2**8?", 256),
    ("What is 15**2?", 225),
    ("What is 10**3?", 1000),
    ("What is 5**3?", 125),
    ("What is 30 * 30?", 900),
    ("What is 4**4?", 256),
    ("What is 7**2?", 49),
    ("What is 100 / 5?", 20),
    ("What is 360 / 20?", 18),
    ("What is 2**7?", 128),
    ("What is 6**2?", 36),
    ("What is 8**2?", 64),
    ("What is 11**2?", 121),
    ("What is 12**2?", 144),
    ("What is 20**2?", 400),
    ("What is 2**6?", 64),
    ("What is 3**3?", 27),
    ("What is 9**2?", 81),
    ("What is 13**2?", 169),
    ("What is 2**9?", 512),
]

grade_9_12 = [
    ("What is 45**2?", 2025),
    ("What is 2**12?", 4096),
    ("What is 33**2?", 1089),
    ("What is 4**5?", 1024),
    ("What is 55**2?", 3025),
    ("What is 10**5?", 100000),
    ("What is 3**6?", 729),
    ("What is 72**2?", 5184),
    ("What is 5**4?", 625),
    ("What is 88**2?", 7744),
    ("What is 6**3?", 216),
    ("What is 99**2?", 9801),
    ("What is 2**11?", 2048),
    ("What is 17**2?", 289),
    ("What is 7**3?", 343),
    ("What is 44**2?", 1936),
    ("What is 8**3?", 512),
    ("What is 27**2?", 729),
    ("What is 2**13?", 8192),
    ("What is 9**3?", 729),
    ("What is 38**2?", 1444),
    ("What is 6**4?", 1296),
    ("What is 51**2?", 2601),
    ("What is 3**7?", 2187),
    ("What is 62**2?", 3844),
    ("What is 5**5?", 3125),
    ("What is 19**2?", 361),
    ("What is 7**4?", 2401),
    ("What is 77**2?", 5929),
    ("What is 2**14?", 16384),
]

# Grade level selection
print("Select a grade level:")
print("1. Grade 1-2 (Basic Addition/Subtraction)")
print("2. Grade 3-5 (Multi-digit & Basic Multiplication/Division)")
print("3. Grade 6-7 (Larger Numbers)")
print("4. Grade 8 (Exponents & Squared)")
print("5. Grade 9-12 (Advanced Exponents)")
print()

while True:
    try:
        grade_choice = int(input("Enter grade level (1-5): "))
        if grade_choice == 1:
            questions = grade_1_2
            grade_name = "Grade 1-2"
        elif grade_choice == 2:
            questions = grade_3_5
            grade_name = "Grade 3-5"
        elif grade_choice == 3:
            questions = grade_6_7
            grade_name = "Grade 6-7"
        elif grade_choice == 4:
            questions = grade_8
            grade_name = "Grade 8"
        elif grade_choice == 5:
            questions = grade_9_12
            grade_name = "Grade 9-12"
        else:
            print("Please enter a number between 1 and 5.\n")
            continue
        break
    except ValueError:
        print("Please enter a valid number.\n")

print()

# Get number of questions from user
while True:
    try:
        num_questions = int(input(f"How many questions would you like? (1-{len(questions)}): "))
        if 1 <= num_questions <= len(questions):
            break
        else:
            print(f"Please enter a number between 1 and {len(questions)}.\n")
    except ValueError:
        print("Please enter a valid number.\n")

print(f"\nStarting {num_questions} {grade_name} questions!\n")
print("=" * 40 + "\n")

# Select random questions
selected_questions = random.sample(questions, num_questions)
score = 0
question_times = []

# Start timer
start_time = time.time()

# Ask each question
for i, (question, correct_answer) in enumerate(selected_questions, 1):
    question_start = time.time()
    
    while True:
        try:
            user_answer = int(input(f"Question {i}/{num_questions}: {question} "))
            break
        except ValueError:
            print("Please enter a valid number.\n")
    
    question_end = time.time()
    question_time = question_end - question_start
    question_times.append(question_time)
    
    if user_answer == correct_answer:
        print("✓ Correct!\n")
        score += 1
    else:
        print(f"✗ Incorrect. The correct answer is {correct_answer}.\n")

# End timer
end_time = time.time()
total_time = end_time - start_time
average_time = total_time / num_questions

# Final score and timing
print("=" * 40)
print(f"Quiz Complete! Your score: {score}/{num_questions}")
percentage = (score / num_questions) * 100
print(f"Percentage: {percentage:.1f}%")
print(f"\nTiming Statistics:")
print(f"Total time: {total_time:.2f} seconds")
print(f"Average time per question: {average_time:.2f} seconds")