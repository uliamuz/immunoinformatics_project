
import pandas as pd

EXCEL_FILE = input("Название Excel-файла: ")
FASTA_FILE = input("Название исходного FASTA-файла: ")
OUTPUT_FILE = input("Название выходного FASTA-файла: ")

df = pd.read_excel(EXCEL_FILE)

fasta_sequences = {}

with open(FASTA_FILE, "r", encoding="utf-8") as file:
    header = None
    sequence = []

    for line in file:
        line = line.strip()

        if line.startswith(">"):
            if header is not None:
                fasta_sequences[header] = "".join(sequence)

            header = line[1:]
            sequence = []

        elif line:
            sequence.append(line)

    if header is not None:
        fasta_sequences[header] = "".join(sequence)
result = []
missing = []

for _, row in df.iterrows():

    i = 1
    protein_name = str(row["Protein description"])
    peptide = fasta_sequences.get(protein_name)

    result.append((f"Candidate{i}", peptide))
    i += 1

with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
    for name, peptide in result:
        file.write(f">{name}\n{peptide}\n")