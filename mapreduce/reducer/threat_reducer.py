#!/usr/bin/env python3

import sys

current_threat = None
total = 0

for line in sys.stdin:
    line = line.strip()

    if not line:
        continue

    threat, count = line.split("\t")
    count = int(count)

    if current_threat == threat:
        total += count
    else:
        if current_threat is not None:
            print(f"{current_threat}\t{total}")

        current_threat = threat
        total = count

if current_threat is not None:
    print(f"{current_threat}\t{total}")
