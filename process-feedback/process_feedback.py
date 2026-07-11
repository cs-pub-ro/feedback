#!/usr/bin/env python3

import sys
import csv


# Maps textual evaluations to numerical scores.
EVAL = {
    "5 - Complet de Acord": 5,
    "4 - ...": 4,
    "3 - ...": 3,
    "2 - ...": 2,
    "1 - Deloc de acord": 1,
    "0 - Nu pot aprecia - Nu se aplica": 0,
}

# Maps attendance intervals to numerical scores.
HOURS = {
    "80% .. 100%": 5,
    "60% .. 80%": 4,
    "40% .. 60%": 3,
    "20% .. 40%": 2,
    "0% .. 20%": 1,
}


# Converts a textual evaluation into its corresponding score.
def get_eval(s):
    return EVAL.get(s, 0)


# Converts the attendance interval into a score.
def get_h(s):
    return HOURS.get(s, 0)


# Converts the expected grade into a numeric value.
def get_nota(s):
    if s == "sub 5":
        return 4

    try:
        return float(s.replace(",", "."))
    except ValueError:
        return 0


# Converts workload answers into numeric values.
def get_load(s):
    if s == "DA":
        return 2
    if s == "NU":
        return 0

    return 1


# Returns the unique values found in a specific column.
def get_uniq_elem_at_column(csv_data, c):
    return sorted(set(line[c] for line in csv_data))


# Computes the average of all valid values from a column.
def average_at_column(csv_data, f, c):
    total = 0
    count = 0

    for line in csv_data:
        if line[c] == "":
            continue

        value = f(line[c])

        if value == 0:
            continue

        total += value
        count += 1

    if count == 0:
        return 0

    return round(total / count, 2)


# Returns the minimum valid value from a column.
def min_at_column(csv_data, f, c):
    values = []

    for line in csv_data:
        if line[c] == "":
            continue

        value = f(line[c])

        if value != 0:
            values.append(value)

    if not values:
        return 0

    return min(values)


# Returns the maximum value from a column.
def max_at_column(csv_data, f, c):
    values = []

    for line in csv_data:
        if line[c] == "":
            continue

        values.append(f(line[c]))

    if not values:
        return 0

    return max(values)


# Builds the header of the output CSV.
def get_header(csv_data):
    header = csv_data[0].copy()
    header[2] = "Categorie"
    header[3] = "Count"
    return header[2:-4]


# Computes statistics for one category.
def get_stats(text, csv_data, f):
    row = [text, len(csv_data)]

    # General evaluation.
    row.append(f(csv_data, get_eval, 4))
    row.append(f(csv_data, get_nota, 5))
    row.append(f(csv_data, get_eval, 6))
    row.append(f(csv_data, get_eval, 7))
    row.append(f(csv_data, get_h, 8))

    # Course evaluation.
    row.append(f(csv_data, get_eval, 9))
    row.append(f(csv_data, get_eval, 10))
    row.append(f(csv_data, get_eval, 11))
    row.append(f(csv_data, get_eval, 12))
    row.append(f(csv_data, get_eval, 13))

    # Laboratory evaluation.
    row.append(f(csv_data, get_eval, 14))
    row.append(f(csv_data, get_eval, 15))
    row.append(f(csv_data, get_eval, 16))
    row.append(f(csv_data, get_eval, 17))
    row.append(f(csv_data, get_eval, 18))

    # Homework evaluation.
    row.append(f(csv_data, float, 19))
    row.append(f(csv_data, get_eval, 20))
    row.append(f(csv_data, get_eval, 21))

    return row


# Computes statistics for every unique category.
def filter_stats(f, f_id, csv_data, writer):
    categories = sorted(f(csv_data, f_id))

    total = 0

    for category in categories:
        rows = [row for row in csv_data if row[f_id] == category]
        stats = get_stats(category, rows, average_at_column)
        total += stats[1]
        writer.writerow(stats)

    return total

# Reads the input CSV, computes statistics and writes the output.
def gather_data(infd, outfd):
    csv_data = []

    reader = csv.reader(infd)

    # Read the CSV until the observations section.
    for line in reader:
        if not line:
            continue

        if line[0].startswith("Obs.:") or line[0] == "":
            break

        csv_data.append(line)

    # Stop if no valid data was found.
    if not csv_data:
        return

    writer = csv.writer(outfd, quoting=csv.QUOTE_ALL)

    # Write the CSV header.
    writer.writerow(get_header(csv_data))

    # Overall statistics.
    writer.writerow([""])
    writer.writerow(get_stats("Minim", csv_data[1:], min_at_column))
    writer.writerow(get_stats("Mediu", csv_data[1:], average_at_column))
    writer.writerow(get_stats("Maxim", csv_data[1:], max_at_column))

    # Statistics grouped by course teachers.
    writer.writerow([""])
    writer.writerow(["Titulari Curs"])
    total_t = filter_stats(get_uniq_elem_at_column, 2, csv_data[1:], writer)
    writer.writerow(["Total:", total_t])

    # Statistics grouped by assistants.
    writer.writerow([""])
    writer.writerow(["Asistenți"])
    total_a = filter_stats(get_uniq_elem_at_column, 3, csv_data[1:], writer)
    writer.writerow(["Total:", total_a])


# Entry point of the program.
def main():
    gather_data(sys.stdin, sys.stdout)


if __name__ == "__main__":
    sys.exit(main())
