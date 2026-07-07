#!/usr/bin/env python3

import sys
import csv


def main():
    # Verifica argumentele din linia de comanda.
    if len(sys.argv) != 3:
        sys.stderr.write(
            "Usage: {} <prof-raw-feedback-csv-file> "
            "<prof-feedback-mapping>\n".format(sys.argv[0])
        )
        sys.exit(1)

    # Dictionar cu informatiile fiecarui profesor.
    profs = {}

    # Citeste statisticile profesorilor.
    with open(sys.argv[2], "rt", newline="") as csvfile:
        reader = csv.reader(csvfile, delimiter=",", quotechar='"')

        # Sare peste antet.
        next(reader, None)

        # Citeste toate inregistrarile.
        for row in reader:
            # Ignora liniile incomplete.
            if len(row) < 6:
                continue

            profs[row[0]] = {
                "ncourses": int(row[1]),
                "nfeedback": int(row[2]),
                "perc": float(row[3]),
                "users": int(row[4]),
                "course_grade": float(row[5]),
                "prof_grade": 0.0,
            }

    # Citeste evaluarile profesorilor.
    with open(sys.argv[1], "rt", newline="") as csvfile:
        reader = csv.reader(csvfile, delimiter=",", quotechar='"')

        # Actualizeaza evaluarea fiecarui profesor.
        for row in reader:
            # Ignora liniile incomplete.
            if len(row) < 11:
                continue

            if row[0] not in profs:
                continue

            # Media intrebarilor dedicate profesorului.
            profs[row[0]]["prof_grade"] = (
                float(row[7])
                + float(row[8])
                + float(row[9])
                + float(row[10])
            ) / 4

    # Afiseaza antetul tabelului.
    print(
        "\"prof\",\"num_cursuri\",\"num_feedback\","
        "\"proc_feedback\",\"num_utilizatori\","
        "\"evaluare_curs\",\"evaluare_prof\""
    )

    # Sorteaza profesorii descrescator dupa evaluare.
    for prof in sorted(
        profs,
        key=lambda name: profs[name]["prof_grade"],
        reverse=True,
    ):
        data = profs[prof]

        print(
            "\"{}\",\"{:d}\",\"{:d}\",\"{:4.2f}\","
            "\"{:d}\",\"{:3.2f}\",\"{:3.2f}\"".format(
                prof,
                data["ncourses"],
                data["nfeedback"],
                data["perc"],
                data["users"],
                data["course_grade"],
                data["prof_grade"],
            )
        )


if __name__ == "__main__":
    sys.exit(main())
