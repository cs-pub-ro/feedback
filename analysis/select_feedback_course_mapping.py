#!/usr/bin/env python3

import sys
import csv
import re


def main():
    # Verifica argumentele primite.
    if len(sys.argv) != 2:
        sys.stderr.write(
            "Usage: {} <all-mapping-course-feedback-csv-file>\n".format(
                sys.argv[0]
            )
        )
        sys.exit(1)

    # Dictionar care retine cursurile ce respecta criteriile de selectie.
    courses = {}

    # Deschide fisierul CSV.
    with open(sys.argv[1], "rt", newline="") as csvfile:
        reader = csv.reader(csvfile, delimiter=",", quotechar='"')

        # Sare peste antet, daca exista.
        next(reader, None)

        # Parcurge toate cursurile.
        for row in reader:
            # Ignora liniile incomplete.
            if len(row) < 5:
                continue

            course = row[0]

            # Se iau in calcul doar cursurile de licenta si master.
            if not re.match(r"[LM]-", course):
                continue

            # Exclude anumite categorii de cursuri.
            if re.match(r"M-.*-Cercetare-", course):
                continue
            if re.match(r"M-.*-CSP-", course):
                continue
            if re.match(r"M-.*-ELD-", course):
                continue
            if re.match(r"M-.*-CSPED-", course):
                continue
            if re.match(r"M-.*-ET-", course):
                continue
            if re.match(r"M-.*-AR-", course):
                continue

            # Ignora denumirile care contin mai multe componente decat formatul standard.
            if re.match(r"[LM]-A[1-4]-S[1-2]-[^-]+-[^-]+-[^-]+", course):
                continue

            # Pastreaza doar cursurile care respecta formatul asteptat.
            if not re.match(r"[LM]-A[1-4]-S[1-2]-", course):
                continue

            # Sunt pastrate doar cursurile cu suficienti utilizatori.
            if int(row[3]) < 5:
                continue

            courses[course] = {
                "nfeedback": int(row[1]),
                "perc": float(row[2]),
                "users": int(row[3]),
                "course_grade": float(row[4]),
            }

    # Afiseaza antetul tabelului.
    print("\"curs\",\"num_feedback\",\"proc_feedback\","
          "\"num_utilizatori\",\"evaluare_curs\"")

    # Afiseaza cursurile selectate.
    for course, data in courses.items():
        print(
            "\"{}\",\"{:d}\",\"{:4.2f}\",\"{:d}\",\"{:3.2f}\"".format(
                course,
                data["nfeedback"],
                data["perc"],
                data["users"],
                data["course_grade"],
            )
        )


if __name__ == "__main__":
    sys.exit(main())
