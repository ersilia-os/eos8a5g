# imports
import os
import csv
import sys
import gzip
import shutil
import tempfile
import molbloom
from molbloom import BloomFilter, buy

# molbloom downloads the zinc-instock filter from Dropbox on first use. Ship it instead:
# the authors' filter, gzipped to stay under GitHub's 100 MiB limit, is decompressed once
# into a temporary folder and handed to molbloom, so buy() never downloads anything.
CHECKPOINTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "checkpoints")
FILTER_GZ = os.path.join(CHECKPOINTS, "zinc-instock.bloom.gz")
FILTER_SIZE = 104857618  # bytes of the decompressed filter, as downloaded by molbloom 2.3.4


def _filter_path():
    path = os.path.join(tempfile.gettempdir(), "eos8a5g", "zinc-instock.bloom")
    if not os.path.exists(path) or os.path.getsize(path) != FILTER_SIZE:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        part = f"{path}.{os.getpid()}.part"
        with gzip.open(FILTER_GZ, "rb") as src, open(part, "wb") as dst:
            shutil.copyfileobj(src, dst)
        os.replace(part, path)  # atomic, so parallel runs never read a half-written file
    return path


molbloom._filters["zinc-instock"] = BloomFilter(_filter_path())

# parse arguments
input_file = sys.argv[1]
output_file = sys.argv[2]
    
# read SMILES from .csv file, assuming one column with header
with open(input_file, "r") as f:
    reader = csv.reader(f)
    next(reader) # skip header
    smiles_list = [r[0] for r in reader]
    
# run model
# the filter stores canonical Kekule SMILES, so canonicalize (needs rdkit) or
# aromatic input never matches
outputs = [buy(smiles, canonicalize=True) for smiles in smiles_list]

# write output in a .csv file
with open(output_file, "w") as f:
    writer = csv.writer(f)
    writer.writerow(["purchasable"]) # header
    for o in outputs:
        writer.writerow([o])
