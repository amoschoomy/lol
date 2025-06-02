#!/bin/bash
#SBATCH --nodes=1
#SBATCH --ntasks-per-node=1
#SBATCH --cpus-per-task=1
#SBATCH --mem=16G
#SBATCH --job-name=embed_berttcr
#SBATCH --time=2:00:00
#SBATCH --partition=general
#SBATCH --account=a_kelvin_tuong
#SBATCH -e embed.error
#SBATCH -o embed.out

# Activate conda
eval "$('/scratch/user/uqachoo1/miniforge3/bin/conda' 'shell.bash' 'hook')"
conda activate 3.7

# Set shared suffix path
SUFFIX="20250114_WGS_20241218_sc_PICA0071-PICA0097_Pool_8"

# Set input and output paths
IN_DIR="/scratch/project/tcr_ml/BertTCR/PICA_GLIPH/${SUFFIX}/"
OUT_DIR="/scratch/project/tcr_ml/BertTCR/PICA_GLIPH_embedding/${SUFFIX}/"

# Run embedding
python ./Codes/BERT_embedding.py --input_dir "$IN_DIR" --output_dir "$OUT_DIR"
