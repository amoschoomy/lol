from pathlib import Path
import re

# === Set your paths here ===
cdr3_base = Path("/scratch/project/tcr_ml/BertTCR/PICA")  # TSV files are assumed here
cluster_base = Path("/scratch/project/tcr_ml/GLIPH2_PICA_cdr3_outputs/")   # Directory with *_cdr3_cluster.txt
output_base = Path("/scratch/project/tcr_ml/BertTCR/PICA_GLIPH")  # Directory to save filtered output

# ============================

# Regex to extract: Pool_Y_X → X
pattern = re.compile(r"Pool_\d+_(\d+)_cdr3_cluster\.txt$")

# Traverse cluster directory tree
for cluster_subdir in cluster_base.rglob("*_Pool_*"):
    if not cluster_subdir.is_dir():
        continue

    pool_name = cluster_subdir.name  # e.g., 20241106_WGS_..._Pool_2
    output_subdir = output_base / pool_name
    cdr3_subdir = cdr3_base / pool_name
    output_subdir.mkdir(parents=True, exist_ok=True)

    for cluster_file in cluster_subdir.glob("*_cdr3_cluster.txt"):
        match = pattern.search(cluster_file.name)
        if not match:
            print(f"[WARNING] Could not extract cluster index from: {cluster_file.name}")
            continue

        index = match.group(1)
        cdr3_file = cdr3_subdir / f"{index}_filtered.tsv"
        output_file = output_subdir / f"{index}_filtered.tsv"

        if not cdr3_file.exists():
            print(f"[WARNING] Missing CDR3 file: {cdr3_file}")
            continue

        with open(cluster_file) as cf:
            cluster_set = set(line.strip() for line in cf if line.strip())

        with open(cdr3_file) as cdr3_in, open(output_file, "w") as cdr3_out:
            header = next(cdr3_in)
            cdr3_out.write(header)  # Write the header line first

            for line in cdr3_in:
                first_col = line.strip().split("\t")[0]
                if first_col in cluster_set:
                    cdr3_out.write(line)

        print(f"[INFO] Filtered: {cdr3_file} → {output_file}")
