
import csv
from collections import defaultdict
from statistics import mean

INPUT_FILE = "raw_output.csv"

LENGTHS = [16, 18, 20]
TOP_N = 20

SCORE_COLUMN = "BepiPred-3.0 linear epitope score"

proteins = defaultdict(list)

with open(INPUT_FILE, "r", newline="", encoding="utf-8-sig") as file:
    reader = csv.DictReader(file)

    for row in reader:
        accession = row["Accession"]
        residue = row["Residue"].strip()
        score = float(row[SCORE_COLUMN])

        proteins[accession].append((residue, score))

all_results = []

for accession, residues in proteins.items():

    for length in LENGTHS:

        for start in range(len(residues) - length + 1):

            window = residues[start:start + length]

            sequence = "".join(item[0] for item in window)
            scores = [item[1] for item in window]

            all_results.append({
                "Accession": accession,
                "Length": length,
                "Start": start + 1,
                "End": start + length,
                "Sequence": sequence,
                "Mean_score": mean(scores)
            })

all_results.sort(
    key=lambda x: x["Mean_score"],
    reverse=True
)

fieldnames = [
    "Accession",
    "Length",
    "Start",
    "End",
    "Sequence",
    "Mean_score"
]

with open("bepipred_all_windows.csv", "w",
          newline="", encoding="utf-8") as file:

    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(all_results)

