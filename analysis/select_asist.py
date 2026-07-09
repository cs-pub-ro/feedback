#!/usr/bin/env python3

import sys
import csv

# Numarul minim de feedback-uri necesar pentru afisare.
NUM_LIMIT = 10


def main():
    # Verifica daca a fost transmis fisierul de intrare.
    if len(sys.argv) != 2:
        sys.stderr.write("Usage: {} <prof-file>\n".format(sys.argv[0]))
        sys.exit(1)

    # Dictionar care retine datele fiecarui asistent.
    asist = {}

    # Deschide fisierul CSV.
    with open(sys.argv[1], "rt", newline="") as csvfile:
        reader = csv.reader(csvfile, delimiter=",", quotechar='"')

        # Sare peste antetul fisierului.
        next(reader, None)

        # Citeste fiecare asistent din fisier.
        for row in reader:
            # Ignora liniile incomplete.
            if len(row) < 4:
                continue

            asist[row[0]] = {
                "nfeedback": int(row[1]),
                "course_grade": float(row[2]),
                "asist_grade": float(row[3]),
            }

    # Afiseaza antetul tabelului rezultat.
    print("\"asist\",\"num_feedback\",\"evaluare_curs\",\"evaluare_prof\"")

    # Sorteaza asistentii descrescator dupa evaluarea primita.
    for name in sorted(
        asist,
        key=lambda x: asist[x]["asist_grade"],
        reverse=True,
    ):
        data = asist[name]

        # Afiseaza doar asistentii cu suficiente feedback-uri.
        if data["nfeedback"] < NUM_LIMIT:
            continue

        print(
            "\"{}\",\"{:d}\",\"{:3.2f}\",\"{:3.2f}\"".format(
                name,
                data["nfeedback"],
                data["course_grade"],
                data["asist_grade"],
            )
        )


if __name__ == "__main__":
    sys.exit(main())
