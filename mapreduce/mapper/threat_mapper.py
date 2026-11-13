#!/usr/bin/env python3

import sys
import csv

reader = csv.reader(sys.stdin)

for row in reader:
    if len(row) != 6:
        continue

    threat = row[5].strip()

    if threat:
        print(f"{threat}\t1")
