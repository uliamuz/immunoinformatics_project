
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data" / "vaccine"

ADJUVANT_FILE = DATA_DIR / "adjuvant.fasta"
CTL_FILE = DATA_DIR / "CTL.fasta"
HTL_FILE = DATA_DIR / "HTL.fasta"
BCELL_FILE = DATA_DIR / "Bcell.fasta"

OUTPUT_FILE = DATA_DIR / "vaccine_construct.fasta"

ADJUVANT_LINKER = "EAAAK"
CTL_LINKER = "AAY"
HTL_LINKER = "GPGPG"
BCELL_LINKER = "KK"

HIS_TAG = "HHHHHH"


def read_fasta(filename):
    sequences = []
    current_sequence = []

    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()

            if not line:
                continue

            if line.startswith(">"):
                if current_sequence:
                    sequences.append("".join(current_sequence))
                    current_sequence = []
            else:
                current_sequence.append(line.upper())

        if current_sequence:
            sequences.append("".join(current_sequence))

    return sequences


def join_epitopes(epitopes, linker):
    return linker.join(epitopes)


adjuvant = read_fasta(ADJUVANT_FILE)
ctl = read_fasta(CTL_FILE)
htl = read_fasta(HTL_FILE)
bcell = read_fasta(BCELL_FILE)

adjuvant_block = adjuvant[0]

ctl_block = join_epitopes(ctl, CTL_LINKER)
htl_block = join_epitopes(htl, HTL_LINKER)
bcell_block = join_epitopes(bcell, BCELL_LINKER)

construct = (
    "M"
    + adjuvant_block
    + ADJUVANT_LINKER
    + ctl_block
    + CTL_LINKER
    + htl_block
    + HTL_LINKER
    + bcell_block
    + HIS_TAG
)

with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
    file.write(">VaccineConstruct\n")
    file.write(construct + "\n")

print(f"Длина конструкции: {len(construct)} aa")