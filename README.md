# AccuKnox Assignment - Python Tasks

Python tasks for the AccuKnox AI Security Engineer Trainee assignment.

## Files

| File | What it does |
|---|---|
| `task1_books.py` | Gets books (title, author, year) from the Open Library API, saves them in SQLite (`books.db`) and prints them |
| `task2_scores.py` | Gets student scores from a JSON file, prints the average and draws a bar chart (`scores_chart.png`) |
| `task3_users.py` | Reads `users.csv` (name, email) and saves the users in SQLite (`users.db`) |
| `scores.json` | Sample student scores used by task 2 |
| `users.csv` | Sample users used by task 3 |
| `Arrush_Vir_Singh_AccuKnox.pdf` | Written answers |

## How to run

```
pip install -r requirements.txt
python task1_books.py
python task2_scores.py
python task3_users.py
```

Python 3 is needed. `sqlite3` and `csv` come with Python.

## Assumptions

- Task 1 uses the Open Library search API: `https://openlibrary.org/search.json?q=python&limit=5`. If a book has no author it is saved as "Unknown", and if it has no year it is saved as empty.
- Task 2: there is no public API for student scores, so `scores.json` in this repo is used as a mock API and is fetched from its raw GitHub link.
- Task 3: the header row of `users.csv` (name, email) also gets saved as a row.
- Running task 1 again adds the same books again (no duplicate check yet).
- Inserts use `?` placeholders so the input is not run as SQL (prevents SQL injection).

## Output

Task 2 chart:

![Scores chart](scores_chart.png)
