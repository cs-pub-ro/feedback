#!/usr/bin/env python3

import sys
import csv
import re


def semester_stats(courses):
    # Dictionar care grupeaza cursurile dupa serie.
    courses_per_semester = {}

    # Grupeaza cursurile care apartin aceleiasi serii.
    for course in courses:
        match = re.match(r"[LM]-A[1-4]-S[1-2]-[^-]+-[^-]+", course)

        if not match:
            continue

        semester = re.match(r"[LM]-A[1-4]-S[1-2]", course).group(0)
        series = course.split("-")[4]
        group = semester + "-" + series

        if group not in courses_per_semester:
            courses_per_semester[group] = {}

        courses_per_semester[group][courses[course]["name"]] = courses[course]

    # Afiseaza antetul tabelului.
    print("\"semestru\",\"bun\",\"bun_prof\",\"bun_num\","
          "\"bun_proc\",\"bun_eval\",\"dif\","
          "\"slab\",\"slab_prof\",\"slab_num\","
          "\"slab_proc\",\"slab_eval\"")

    # Determina cel mai bun si cel mai slab curs din fiecare serie.
    for group, data in courses_per_semester.items():

        # Sunt necesare cel putin doua cursuri pentru comparatie.
        if len(data) < 2:
            continue

        best = max(data.values(), key=lambda course: course["course_grade"])
        worst = min(data.values(), key=lambda course: course["course_grade"])

        print(
            "\"{}\",\"{}\",\"{}\",\"{:d}\",\"{:4.2f}\","
            "\"{:3.2f}\",\"{:3.2f}\","
            "\"{}\",\"{}\",\"{:d}\",\"{:4.2f}\",\"{:3.2f}\"".format(
                group,
                best["name"],
                best["prof"],
                best["nfeedback"],
                best["perc"],
                best["course_grade"],
                best["course_grade"] - worst["course_grade"],
                worst["name"],
                worst["prof"],
                worst["nfeedback"],
                worst["perc"],
                worst["course_grade"],
            )
        )


def main():
    # Verifica argumentele primite.
    if len(sys.argv) != 2:
        sys.stderr.write(
            "Usage: {} <course-feedback-csv-file>\n".format(sys.argv[0])
        )
        sys.exit(1)

    # Dictionar cu informatiile fiecarui curs.
    courses = {}

    with open(sys.argv[1], "rt", newline="") as csvfile:
        reader = csv.reader(csvfile, delimiter=",", quotechar='"')

        # Sare peste antet.
        next(reader, None)

        # Citeste toate cursurile din fisier.
        for row in reader:
            if len(row) < 6:
                continue

            courses[row[0]] = {
                "name": row[0],
                "prof": row[1],
                "nfeedback": int(row[2]),
                "perc": float(row[3]),
                "users": int(row[4]),
                "course_grade": float(row[5]),
            }

    semester_stats(courses)


if __name__ == "__main__":
    sys.exit(main())
