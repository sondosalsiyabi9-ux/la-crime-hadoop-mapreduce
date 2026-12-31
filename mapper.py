#!/usr/bin/env python
# mapper.py
# Task 4 - Mapper for the LA crime MapReduce job (Hadoop Streaming)
# Input : crime_clean.tsv  ->  area_name <TAB> crime_description
# Output: two key-value pairs for each record
#         AREA:<area_name>      <TAB> 1
#         CRIME:<crime_description> <TAB> 1

import sys


class CrimeMapper(object):

    def map(self, line):
        line = line.strip()
        data = line.split("\t")

        # skip empty or broken lines
        if len(data) != 2:
            return

        area = data[0].strip()
        crime = data[1].strip()

        if area == "" or crime == "":
            return

        # emit (key, 1) for the area and for the crime type
        print("AREA:%s\t%d" % (area, 1))
        print("CRIME:%s\t%d" % (crime, 1))


if __name__ == "__main__":
    mapper = CrimeMapper()
    for line in sys.stdin:
        mapper.map(line)
