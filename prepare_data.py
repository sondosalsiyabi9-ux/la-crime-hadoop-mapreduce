#!/usr/bin/env python
# -*- coding: utf-8 -*-
# prepare_data.py
# Task 3 - Data Preparation
# This script reads the original LA crime CSV file and prepares a clean
# tab-separated file with only the columns needed for the MapReduce job:
#   area_name <TAB> crime_description
# Why: some text values contain commas, e.g. "RAPE, FORCIBLE", so a simple
# split(",") in the Mapper would break the columns. The csv module reads
# quoted values correctly, and the tab separator makes the Mapper simple.
#
# Usage: python prepare_data.py <input.csv> <output.tsv>

import sys
import csv

if len(sys.argv) != 3:
    print("Usage: python prepare_data.py <input.csv> <output.tsv>")
    sys.exit(1)

input_file = sys.argv[1]
output_file = sys.argv[2]

# open the files (Cloudera uses Python 2, this also works on Python 3)
if sys.version_info[0] >= 3:
    fin = open(input_file, "r", newline="", encoding="utf-8")
    fout = open(output_file, "w", encoding="utf-8")
else:
    fin = open(input_file, "rb")
    fout = open(output_file, "w")

reader = csv.reader(fin)

# read the header and find the columns by name (not by number)
header = [h.strip().lower() for h in next(reader)]
try:
    area_index = header.index("area_name")
    crime_index = header.index("crime_description")
except ValueError:
    print("Column not found. The header is:")
    print(header)
    sys.exit(1)

total_rows = 0
kept_rows = 0
skipped_rows = 0

for row in reader:
    total_rows += 1

    # skip broken rows that do not have enough columns
    if len(row) <= max(area_index, crime_index):
        skipped_rows += 1
        continue

    # clean the values: remove spaces and any tab inside the text
    area = row[area_index].replace("\t", " ").strip()
    crime = row[crime_index].replace("\t", " ").strip()

    # skip rows with missing area or crime type
    if area == "" or crime == "":
        skipped_rows += 1
        continue

    fout.write(area + "\t" + crime + "\n")
    kept_rows += 1

fin.close()
fout.close()

print("Total records read : %d" % total_rows)
print("Records kept       : %d" % kept_rows)
print("Records skipped    : %d" % skipped_rows)
