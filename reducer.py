#!/usr/bin/env python
# reducer.py
# Task 5 - Reducer for the LA crime MapReduce job (Hadoop Streaming)
# Hadoop sorts the Mapper output by key, so all the values of the same key
# come together. The Reducer adds the values of each key and prints the total.
# Output: key <TAB> total_count

import sys


class CrimeReducer(object):

    def __init__(self):
        self.current_key = None
        self.current_count = 0

    def reduce(self, key, count):
        # same key as before -> add to the total
        if key == self.current_key:
            self.current_count += count
        else:
            # new key -> print the total of the previous key
            self.emit()
            self.current_key = key
            self.current_count = count

    def emit(self):
        if self.current_key is not None:
            print("%s\t%d" % (self.current_key, self.current_count))


if __name__ == "__main__":
    reducer = CrimeReducer()
    for line in sys.stdin:
        line = line.strip()
        data = line.split("\t")
        if len(data) != 2:
            continue
        key = data[0]
        try:
            count = int(data[1])
        except ValueError:
            continue
        reducer.reduce(key, count)
    # print the last key
    reducer.emit()
