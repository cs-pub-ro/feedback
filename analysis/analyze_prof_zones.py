#!/usr/bin/env python3

import sys
import csv

# Prag minim pentru procentul de feedback.
PERC_LIMIT = 7.0

# Numar minim de feedback-uri necesar pentru includerea profesorului.
NUM_LIMIT = 15


def stats(profs):
    # Dictionar care grupeaza profesorii in functie de evaluare.
    zones = {
        "4-5": {"nfeedback": 0, "eval": 0.0, "users": 0, "num": 0},
        "3-4": {"nfeedback": 0, "eval": 0.0, "users": 0, "num": 0},
        "2-3": {"nfeedback": 0, "eval": 0.0, "users": 0, "num": 0},
        "1-2": {"nfeedback": 0, "eval": 0.0, "users": 0, "num": 0},
    }

    # Incadreaza fiecare profesor in intervalul corespunzator.
    for prof in profs.values():
        if prof["prof_grade"] > 4:
            zone = "4-5"
        elif prof["prof_grade"] > 3:
            zone = "3-4"
        elif prof["prof_grade"] > 2:
            zone = "2-3"
        else:
            zone = "1-2"

        zones[zone]["num"] += 1
        zones[zone]["nfeedback"] += prof["nfeedback"]
        zones[zone]["eval"] += (
            prof["nfeedback"] * prof["prof_grade"]
        )
        zones[zone]["users"] += prof["users"]

    # Afiseaza rezultatele.
    print("\"zona\",\"num_prof\",\"proc_prof\","
          "\"n_med_feedback\",\"proc_med\",\"eval_med\"")

    total_prof = len(profs)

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
                100.0 * data["num"] / total_prof,
                data["nfeedback"] / data["num"],
                100.0 * data["nfeedback"] / data["users"],
                data["eval"] / data["nfeedback"],
            )
        )


def main():
    # Verifica argumentele din linia de comanda.
    if len(sys.argv) != 2:
        sys.stderr.write("Usage: {} <prof-file>\n".format(sys.argv[0]))
        sys.exit(1)

    # Dictionar cu informatiile fiecarui profesor.
    profs = {}

    with open(sys.argv[1], "rt", newline="") as csvfile:
        reader = csv.reader(csvfile, delimiter=",", quotechar='"')

        # Sare peste antet.
        next(reader, None)

        # Citeste toate inregistrarile.
        for row in reader:
            if len(row) < 7:
                continue

            # Sunt pastrati doar profesorii care indeplinesc pragurile minime.
            if float(row[3]) < PERC_LIMIT or int(row[2]) < NUM_LIMIT:
                continue

            profs[row[0]] = {
                "ncourses": int(row[1]),
                "nfeedback": int(row[2]),
                "perc": float(row[3]),
                "users": int(row[4]),
                "course_grade": float(row[5]),
                "prof_grade": float(row[6]),
            }

    stats(profs)


if __name__ == "__main__":
    sys.exit(main())
