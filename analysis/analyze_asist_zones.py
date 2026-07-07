#!/usr/bin/env python3

import sys
import csv

# Numarul minim de feedback-uri necesar pentru includerea asistentului.
NUM_LIMIT = 10


def stats(asist):
    # Dictionar care grupeaza asistentii in functie de evaluare.
    zones = {
        "4-5": {"nfeedback": 0, "eval": 0.0, "num": 0},
        "3-4": {"nfeedback": 0, "eval": 0.0, "num": 0},
        "2-3": {"nfeedback": 0, "eval": 0.0, "num": 0},
        "1-2": {"nfeedback": 0, "eval": 0.0, "num": 0},
    }

    # Incadreaza fiecare asistent in zona corespunzatoare.
    for assistant in asist.values():
        if assistant["asist_grade"] > 4:
            zone = "4-5"
        elif assistant["asist_grade"] > 3:
            zone = "3-4"
        elif assistant["asist_grade"] > 2:
            zone = "2-3"
        else:
            zone = "1-2"

        zones[zone]["num"] += 1
        zones[zone]["nfeedback"] += assistant["nfeedback"]
        zones[zone]["eval"] += (
            assistant["nfeedback"] * assistant["asist_grade"]
        )

    # Afiseaza rezultatele.
    print("\"zona\",\"num_prof\",\"proc_prof\","
          "\"n_med_feedback\",\"eval_med\"")

    total_asist = len(asist)

    for zone, data in zones.items():
        if data["num"] == 0:
            continue

        # Evita impartirea la zero.
        if data["nfeedback"] == 0:
            continue

        print(
            "\"{}\",\"{:d}\",\"{:4.2f}\",\"{:5.2f}\",\"{:3.2f}\"".format(
                zone,
                data["num"],
                100.0 * data["num"] / total_asist,
                data["nfeedback"] / data["num"],
                data["eval"] / data["nfeedback"],
            )
        )


def main():
    # Verifica argumentele din linia de comanda.
    if len(sys.argv) != 2:
        sys.stderr.write("Usage: {} <prof-file>\n".format(sys.argv[0]))
        sys.exit(1)

    # Dictionar cu informatiile fiecarui asistent.
    asist = {}

    with open(sys.argv[1], "rt", newline="") as csvfile:
        reader = csv.reader(csvfile, delimiter=",", quotechar='"')

        # Sare peste antet.
        next(reader, None)

        # Citeste toate inregistrarile.
        for row in reader:
            if len(row) < 4:
                continue

            # Sunt pastrati doar asistentii cu suficiente feedback-uri.
            if int(row[1]) < NUM_LIMIT:
                continue

            asist[row[0]] = {
                "nfeedback": int(row[1]),
                "course_grade": float(row[2]),
                "asist_grade": float(row[3]),
            }

    stats(asist)


if __name__ == "__main__":
    sys.exit(main())
