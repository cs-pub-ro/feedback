#!/usr/bin/env python3

import sys
import csv


def main():
    # Verifica argumentele din linia de comanda.
    if len(sys.argv) != 2:
        sys.stderr.write(
            "Usage: {} <raw-mapping-course-feedback-csv-file>\n".format(
                sys.argv[0]
            )
        )
        sys.exit(1)

    # Dictionar cu informatiile fiecarui curs.
    courses = {}

    # Deschide fisierul CSV.
    with open(sys.argv[1], "rt", newline="") as csvfile:
        reader = csv.reader(csvfile, delimiter=",", quotechar='"')

        # Citeste toate cursurile.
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

    # Afiseaza antetul tabelului.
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

        print(
            "\"{}\",\"{}\",\"{:d}\",\"{:4.2f}\","
            "\"{:d}\",\"{:3.2f}\"".format(
                course,
                data["prof"],
                data["nfeedback"],
                data["perc"],
                data["users"],
                data["course_grade"],
            )
        )


if __name__ == "__main__":
    sys.exit(main())
