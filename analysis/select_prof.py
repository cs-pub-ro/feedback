#!/usr/bin/env python3

import sys
import csv

# Prag minim pentru procentul de feedback.
PERC_LIMIT = 7.0

# Numar minim de feedback-uri necesar pentru afisare.
NUM_LIMIT = 15


def main():
    # Verifica numarul de argumente primite.
    if len(sys.argv) != 2:
        sys.stderr.write("Usage: {} <prof-file>\n".format(sys.argv[0]))
        sys.exit(1)

    # Dictionar care retine informatiile fiecarui profesor.
    profs = {}

    # Deschide fisierul CSV.
    with open(sys.argv[1], "rt", newline="") as csvfile:
        reader = csv.reader(csvfile, delimiter=",", quotechar='"')

        # Sare peste antet.
        next(reader, None)

        # Citeste fiecare profesor din fisier.
        for row in reader:
            # Ignora liniile incomplete.
            if len(row) < 7:
                continue

            profs[row[0]] = {
                "ncourses": int(row[1]),
                "nfeedback": int(row[2]),
                "perc": float(row[3]),
                "users": int(row[4]),
                "course_grade": float(row[5]),
                "prof_grade": float(row[6]),
            }

    # Afiseaza antetul tabelului.
    print("\"prof\",\"num_cursuri\",\"num_feedback\",\"proc_feedback\","
          "\"num_utilizatori\",\"evaluare_curs\",\"evaluare_prof\"")

    # Sorteaza profesorii descrescator dupa evaluarea profesorului.
    for prof in sorted(
        profs,
        key=lambda name: profs[name]["prof_grade"],
        reverse=True,
    ):
        data = profs[prof]

        # Afiseaza doar profesorii care indeplinesc pragurile minime.
        if data["perc"] < PERC_LIMIT or data["nfeedback"] < NUM_LIMIT:
            continue

        print("\"{}\",\"{:d}\",\"{:d}\",\"{:4.2f}\",\"{:d}\",\"{:3.2f}\",\"{:3.2f}\"".format(prof,data["ncourses"],data["nfeedback"],data["perc"],data["users"],data["course_grade"],data["prof_grade"],))


if __name__ == "__main__":
    sys.exit(main())
