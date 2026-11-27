def calculate_score(answers, correct_answers):
    score = 0
    for i in range(len(correct_answers)):
        if answers[i] == correct_answers[i]:
            score += 1
    return score


answers = ["A", "B", "C"]
correct_answers = ["A", "B", "D"]

score = calculate_score(answers, correct_answers)

print("Online Quiz Result")
print("Total Questions:", len(correct_answers))
print("Correct Answers:", score)
print("Wrong Answers:", len(correct_answers) - score)
print("Final Score:", score, "/", len(correct_answers))
