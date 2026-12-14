import requests
import matplotlib.pyplot as plt

def analyze_student_scores():
    # assumption: there is no public scores api, so scores.json in this repo works as a mock api
    scores_url = "https://raw.githubusercontent.com/iamarrushvirsingh-ops/accuknox-assignment/main/scores.json"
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

    if student_count == 0:
        print("No scores found")
        return

    average_score = total_score / student_count
    print("Average is:", average_score)

    plt.bar(student_names, student_scores)
    plt.xlabel("Students")
    plt.ylabel("Scores")
    plt.title("Test Scores")
    plt.savefig("scores_chart.png")
    plt.show()

analyze_student_scores()
