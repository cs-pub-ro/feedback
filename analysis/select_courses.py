#!/usr/bin/env python3

"""
Afiseaza cursurile ordonate descrescator dupa evaluarea primita.

Sunt afisate doar cursurile care au:
    - un procent minim de feedback (PERC_LIMIT);
    - un numar minim de raspunsuri (NUM_LIMIT).
"""

import csv
import sys

# Prag minim pentru procentul de feedback.
PERC_LIMIT = 7.0

# Numarul minim de formulare completate.
NUM_LIMIT = 3


def main():
    """
    Citeste datele despre cursuri dintr-un fisier CSV si afiseaza
    cursurile ordonate dupa evaluarea obtinuta.
    """

    # Verifica existenta argumentului din linia de comanda.
    if len(sys.argv) != 2:
        sys.stderr.write(
            f"Usage: {sys.argv[0]} <raw-mapping-course-feedback-csv-file>\n"
        )
        return 1

    # Dictionar ce memoreaza informatiile fiecarui curs.
    courses = {}

    # Deschide fisierul CSV.
    with open(sys.argv[1], "rt", newline="") as csvfile:
        reader = csv.reader(csvfile, delimiter=",", quotechar='"')

        # Daca fisierul contine antet, acesta este ignorat.
        next(reader, None)

        # Citeste fiecare curs din fisier.
        for row in reader:

            # Ignora liniile incomplete.
            if len(row) < 6:
                continue

            courses[row[0]] = {
                "prof": row[1],
                "nfeedback": int(row[2]),
                "perc": float(row[3]),
                "users": int(row[4]),
                "course_grade": float(row[5]),
            }

    # Antetul rezultatului.
    print(
        "\"curs\",\"prof\",\"num_feedback\","
        "\"proc_feedback\",\"num_utilizatori\",\"evaluare_curs\""
    )

    # Sorteaza cursurile descrescator dupa evaluare.
    for course in sorted(
        courses,
        key=lambda name: courses[name]["course_grade"],
        reverse=True,
    ):

        data = courses[course]

        # Sunt afisate doar cursurile care respecta pragurile impuse.
        if data["perc"] < PERC_LIMIT or data["nfeedback"] < NUM_LIMIT:
            continue

        print(
            "\"{}\",\"{}\",\"{:d}\",\"{:4.2f}\",\"{:d}\",\"{:3.2f}\"".format(
                course,
                data["prof"],
                data["nfeedback"],
                data["perc"],
                data["users"],
                data["course_grade"],
            )
        )

    return 0


if __name__ == "__main__":
    sys.exit(main())
