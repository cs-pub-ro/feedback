#!/bin/bash

# Exit immediately if a command exits with a non-zero status
set -e

# Verify that exactly one argument (the data directory) is provided and exists
if [ $# -ne 1 ] || [ ! -d "$1" ]; then
    echo "Usage: $0 DIR_DATA" 1>&2
    exit 1
fi

# Verify that ssconvert is installed
if ! command -v ssconvert &> /dev/null; then
    echo 'Error: ssconvert is missing (please install the "gnumeric" package).' 1>&2
    exit 1
fi

# Change directory into the target folder safely
pushd "$1" &> /dev/null

# Set IFS to newline and enable nullglob to safely list both .xls and .xlsx files
IFS=$'\n'
shopt -s nullglob

# Iterate through both older .xls and newer .xlsx files
for file in *.xls *.xlsx; do
    # Strip the original extension and append .csv (prevents names like .xlsx.csv)
    csv_file="${file%.*}.csv"
    echo "Convert $file to $csv_file ..."
    
    # Run conversion, warning on failure rather than swallowing it silently
    if ! ssconvert "$file" "$csv_file" &> /dev/null; then
        echo "Warning: Failed to convert '$file' to '$csv_file'." 1>&2
    fi
done

# Return to the original directory safely
popd &> /dev/null

