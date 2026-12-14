import requests
import matplotlib.pyplot as plt

def analyze_student_scores():
    scores_url = "https://api.example.com/scores"
    response = requests.get(scores_url)
    student_data = response.json()

    student_names = []
    student_scores = []
    total_score = 0
    student_count = 0

    for student in student_data:
        student_names.append(student["name"])
        score = student["score"]
        student_scores.append(score)
        total_score = total_score + score
        student_count += 1

    average_score = total_score / student_count
    print("Average is:", average_score)

    plt.bar(student_names, student_scores)
    plt.xlabel("Students")
    plt.ylabel("Scores")
    plt.title("Test Scores")

analyze_student_scores()
