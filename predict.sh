#!/bin/bash
#SBATCH --nodes=1
#SBATCH --ntasks-per-node=1
#SBATCH --cpus-per-task=1
#SBATCH --mem=24G
#SBATCH --job-name=predict_berttcr
#SBATCH --time=2:00:00
#SBATCH --partition=general
#SBATCH --qos=normal
#SBATCH --account=a_chrc
#SBATCH -e run.error
#SBATCH -o run.out

# === Define dataset ID ===
# === Set up environment ===
eval "$('/scratch/user/uqachoo1/miniforge3/bin/conda' 'shell.bash' 'hook')"
conda activate 3.8

# === Run prediction ===
python ./Codes/BertTCR_prediction.py \
  --sample_dir /scratch/project/tcr_ml/BertTCR/theragen_embedding/ \
  --model_file /scratch/project/tcr_ml/BertTCR/TrainedModels/Pretrained_multiple_cancer_detection.pth \
  --device cpu \
  --output /scratch/project/tcr_ml/BertTCR/Results/theragen.tsv
