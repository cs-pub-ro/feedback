#!/usr/bin/env python3

import sys
import csv

# Statisticile sunt calculate doar pentru cursurile existente in fisier.
def stats(courses):
    # Dictionar care grupeaza cursurile in functie de evaluare.
    zones = {
        "4-5": {"nfeedback": 0, "eval": 0.0, "users": 0, "num": 0},
        "3-4": {"nfeedback": 0, "eval": 0.0, "users": 0, "num": 0},
        "2-3": {"nfeedback": 0, "eval": 0.0, "users": 0, "num": 0},
        "1-2": {"nfeedback": 0, "eval": 0.0, "users": 0, "num": 0},
    }

    # Incadreaza fiecare curs in intervalul corespunzator.
    for course in courses.values():
        if course["course_grade"] > 4:
            zone = "4-5"
        elif course["course_grade"] > 3:
            zone = "3-4"
        elif course["course_grade"] > 2:
            zone = "2-3"
        else:
            zone = "1-2"

        zones[zone]["num"] += 1
        zones[zone]["nfeedback"] += course["nfeedback"]
        zones[zone]["eval"] += (
            course["nfeedback"] * course["course_grade"]
        )
        zones[zone]["users"] += course["users"]

    # Afiseaza antetul tabelului.
    print("\"zona\",\"num_cursuri\",\"proc_cursuri\","
          "\"n_med_feedback\",\"proc_med\",\"eval_med\"")

    total_courses = len(courses)

    # Afiseaza statisticile pentru fiecare interval.
    for zone, data in zones.items():
        if data["num"] == 0:
            continue

        # Evita impartirea la zero.
        if data["users"] == 0 or data["nfeedback"] == 0:
            continue

        print(
            "\"{}\",\"{:d}\",\"{:4.2f}\",\"{:5.2f}\","
            "\"{:4.2f}\",\"{:3.2f}\"".format(
                zone,
                data["num"],
                100.0 * data["num"] / total_courses,
                data["nfeedback"] / data["num"],
                100.0 * data["nfeedback"] / data["users"],
                data["eval"] / data["nfeedback"],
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

    stats(courses)


if __name__ == "__main__":
    sys.exit(main())
