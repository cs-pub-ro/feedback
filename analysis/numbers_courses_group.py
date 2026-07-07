#!/usr/bin/env python3

import sys
import csv
import re

# Prag minim pentru procentul de feedback.
PERC_LIMIT = 7.0

# Numar minim de feedback-uri necesar.
NUM_LIMIT = 3


def semester_stats(courses):
    # Dictionar care retine statisticile pentru fiecare grup.
    courses_per_group = {}

    # Grupeaza cursurile dupa semestru.
    for course in courses:
        match = re.match(r"[LM]-A[1-4]-S[1-2]", course)

        if not match:
            continue

        group = match.group(0)

        if group not in courses_per_group:
            courses_per_group[group] = {
                "count_all": 0,
                "count_not_zero": 0,
                "count_over_perc": 0,
            }

        courses_per_group[group]["count_all"] += 1

        if courses[course]["nfeedback"] > 0:
            courses_per_group[group]["count_not_zero"] += 1

        if (
            courses[course]["perc"] >= PERC_LIMIT
            and courses[course]["nfeedback"] >= NUM_LIMIT
        ):
            courses_per_group[group]["count_over_perc"] += 1

    # Grupeaza cursurile dupa an.
    for course in courses:
        match = re.match(r"[LM]-A[1-4]", course)

        if not match:
            continue

        group = match.group(0)

        if group not in courses_per_group:
            courses_per_group[group] = {
                "count_all": 0,
                "count_not_zero": 0,
                "count_over_perc": 0,
            }

        courses_per_group[group]["count_all"] += 1

        if courses[course]["nfeedback"] > 0:
            courses_per_group[group]["count_not_zero"] += 1

        if (
            courses[course]["perc"] >= PERC_LIMIT
            and courses[course]["nfeedback"] >= NUM_LIMIT
        ):
            courses_per_group[group]["count_over_perc"] += 1

    # Grupeaza cursurile dupa ciclul de studii.
    for course in courses:
        match = re.match(r"[LM]", course)

        if not match:
            continue

        group = match.group(0)

        if group not in courses_per_group:
            courses_per_group[group] = {
                "count_all": 0,
                "count_not_zero": 0,
                "count_over_perc": 0,
            }

        courses_per_group[group]["count_all"] += 1

        if courses[course]["nfeedback"] > 0:
            courses_per_group[group]["count_not_zero"] += 1

        if (
            courses[course]["perc"] >= PERC_LIMIT
            and courses[course]["nfeedback"] >= NUM_LIMIT
        ):
            courses_per_group[group]["count_over_perc"] += 1

    # Calculeaza statisticile pentru toate cursurile.
    courses_per_group["all"] = {
        "count_all": 0,
        "count_not_zero": 0,
        "count_over_perc": 0,
    }

    for course in courses:
        courses_per_group["all"]["count_all"] += 1

        if courses[course]["nfeedback"] > 0:
            courses_per_group["all"]["count_not_zero"] += 1

        if (
            courses[course]["perc"] >= PERC_LIMIT
            and courses[course]["nfeedback"] >= NUM_LIMIT
        ):
            courses_per_group["all"]["count_over_perc"] += 1

    # Afiseaza rezultatele.
    print("\"grup\",\"total\",\"non_zero\",\"cu_procentaj\"")

    for group, data in courses_per_group.items():
        print(
            "\"{}\",\"{:d}\",\"{:d}\",\"{:d}\"".format(
                group,
                data["count_all"],
                data["count_not_zero"],
                data["count_over_perc"],
            )
        )


def main():
    # Verifica argumentele primite.
    if len(sys.argv) != 2:
        sys.stderr.write(
            "Usage: {} <full-mapping-course-feedback-csv-file>\n".format(
                sys.argv[0]
            )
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
            if len(row) < 5:
                continue

            courses[row[0]] = {
                "name": row[0],
                "nfeedback": int(row[1]),
                "perc": float(row[2]),
                "users": int(row[3]),
                "course_grade": float(row[4]),
            }

    semester_stats(courses)


if __name__ == "__main__":
    sys.exit(main())
