#!/bin/bash
#SBATCH --nodes=1
#SBATCH --ntasks-per-node=1
#SBATCH --cpus-per-task=1
#SBATCH --mem=16G
#SBATCH --job-name=embed_berttcr
#SBATCH --time=2:00:00
#SBATCH --partition=general
#SBATCH --account=a_chrc
#SBATCH -e embed.error
#SBATCH -o embed.out

# Activate conda
eval "$('/scratch/user/uqachoo1/miniforge3/bin/conda' 'shell.bash' 'hook')"
conda activate 3.8


# Set input and output paths
IN_DIR="/scratch/project/tcr_ml/BertTCR/theragen"
OUT_DIR="/scratch/project/tcr_ml/BertTCR/theragen_embedding"

# Run embedding
python ./Codes/BERT_embedding.py --input_dir "$IN_DIR" --output_dir "$OUT_DIR"
