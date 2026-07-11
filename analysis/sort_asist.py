#!/usr/bin/env python3

import sys
import csv


def main():
    # Verifica argumentele din linia de comanda.
    if len(sys.argv) != 2:
        sys.stderr.write(
            "Usage: {} <asist-raw-feedback-csv-file>\n".format(sys.argv[0])
        )
        sys.exit(1)

    # Dictionar cu informatiile fiecarui asistent.
    asist = {}

    # Deschide fisierul CSV.
    with open(sys.argv[1], "rt", newline="") as csvfile:
        reader = csv.reader(csvfile, delimiter=",", quotechar='"')

        # Citeste toate inregistrarile.
        for row in reader:
            # Ignora liniile incomplete.
            if len(row) < 16:
                continue

            asist[row[0]] = {
                "nfeedback": int(row[1]),
                "course_grade": float(row[2]),
                # Media intrebarilor dedicate evaluarii asistentului.
                "asist_grade": (
                    float(row[12])
                    + float(row[13])
                    + float(row[14])
                    + float(row[15])
                ) / 4,
            }

    # Afiseaza antetul tabelului.
    print("\"asist\",\"num_feedback\",\"evaluare_curs\",\"evaluare_prof\"")

    # Sorteaza asistentii descrescator dupa evaluare.
    for assistant in sorted(
        asist,
        key=lambda name: asist[name]["asist_grade"],
        reverse=True,
    ):
        data = asist[assistant]

        print(
            "\"{}\",\"{:d}\",\"{:3.2f}\",\"{:3.2f}\"".format(
                assistant,
                data["nfeedback"],
                data["course_grade"],
                data["asist_grade"],
            )
        )


if __name__ == "__main__":
    sys.exit(main())
