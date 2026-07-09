#!/usr/bin/env python3

import sys
import csv
import re


def semester_stats(courses):
    # Dictionar care retine statisticile pentru fiecare serie.
    courses_per_semester = {}

    # Grupeaza cursurile dupa serie.
    for course in courses:
        match = re.match(r"[LM]-A[1-4]-S[1-2]-[^-]+-[^-]+", course)

        if not match:
            continue

        semester = re.match(r"[LM]-A[1-4]-S[1-2]", course).group(0)
        series = course.split("-")[4]
        group = semester + "-" + series

        if group not in courses_per_semester:
            courses_per_semester[group] = {
                "count": 0,
                "nfeedback": 0,
                "users": 0,
                "val": 0.0,
            }

        courses_per_semester[group]["count"] += 1
        courses_per_semester[group]["nfeedback"] += courses[course]["nfeedback"]
        courses_per_semester[group]["users"] += courses[course]["users"]
        courses_per_semester[group]["val"] += (
            courses[course]["course_grade"] *
            courses[course]["nfeedback"]
        )

    # Afiseaza rezultatele pentru seriile care contin cel putin doua cursuri.
    print("\"grup\",\"num_cursuri\",\"num_feedback\","
          "\"proc_feedback\",\"num_utilizatori\",\"evaluare\"")

    for group, data in courses_per_semester.items():

        # Sunt afisate doar seriile cu mai multe cursuri.
        if data["count"] < 2:
            continue

        # Evita impartirea la zero.
        if data["users"] == 0 or data["nfeedback"] == 0:
            continue

        print(
            "\"{}\",\"{:d}\",\"{:d}\",\"{:4.2f}\",\"{:d}\",\"{:3.2f}\"".format(
                group,
                data["count"],
                data["nfeedback"],
                100.0 * data["nfeedback"] / data["users"],
                data["users"],
                data["val"] / data["nfeedback"],
            )
        )


def main():
    # Verifica argumentele primite.
    if len(sys.argv) != 2:
        sys.stderr.write(
            "Usage: {} <mapping-course-feedback-csv-file>\n".format(sys.argv[0])
        )
        sys.exit(1)

    # Dictionar cu informatiile fiecarui curs.
    courses = {}

    with open(sys.argv[1], "rt", newline="") as csvfile:
        reader = csv.reader(csvfile, delimiter=",", quotechar='"')

        # Sare peste antet.
        next(reader, None)

        # Citeste toate cursurile.
        for row in reader:
            if len(row) < 6:
                continue

            courses[row[0]] = {
                "name": row[0],
                "nfeedback": int(row[2]),
                "perc": float(row[3]),
                "users": int(row[4]),
                "course_grade": float(row[5]),
            }

    semester_stats(courses)


if __name__ == "__main__":
    sys.exit(main())
