import pyarrow.parquet as pq
import csv
import sys

INPUT = "/home/anits-csm/Downloads/archive(1)/cic-collection.parquet"

columns = [
    "Flow Duration",
    "Total Fwd Packets",
    "Total Backward Packets",
    "Flow Bytes/s",
    "SYN Flag Count",
    "ClassLabel"
]

parquet_file = pq.ParquetFile(INPUT)
writer = csv.writer(sys.stdout)

global_index = 0
sample_count = 0
interval = 92

for batch in parquet_file.iter_batches(
    batch_size=10000,
    columns=columns
):
    data = batch.to_pydict()

    for i in range(len(data["ClassLabel"])):

        if global_index % interval == 0:

            values = [
                data["Flow Duration"][i],
                data["Total Fwd Packets"][i],
                data["Total Backward Packets"][i],
                data["Flow Bytes/s"][i],
                data["SYN Flag Count"][i],
                data["ClassLabel"][i]
            ]

            if all(v is not None for v in values):
                writer.writerow(values)
                sample_count += 1

        global_index += 1

sys.stderr.write(f"Total sampled records: {sample_count}\n")
