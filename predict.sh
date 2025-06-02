#!/bin/bash
#SBATCH --nodes=1
#SBATCH --ntasks-per-node=1
#SBATCH --cpus-per-task=1
#SBATCH --mem=24G
#SBATCH --job-name=predict_berttcr
#SBATCH --time=1:00:00
#SBATCH --partition=general
#SBATCH --qos=normal
#SBATCH --account=a_kelvin_tuong
#SBATCH -e run.error
#SBATCH -o run.out

# === Define dataset ID ===
DATASET_ID="20241106_WGS_20241106_sc_PICA0033-PICA0069_Pool_2"
mkdir -p /scratch/project/tcr_ml/BertTCR/Results/PICA_GLIPH/${DATASET_ID}
# === Set up environment ===
eval "$('/scratch/user/uqachoo1/miniforge3/bin/conda' 'shell.bash' 'hook')"
conda activate 3.7

# === Run prediction ===
python ./Codes/BertTCR_prediction.py \
  --sample_dir /scratch/project/tcr_ml/BertTCR/PICA_GLIPH_embedding/${DATASET_ID} \
  --model_file /scratch/project/tcr_ml/BertTCR/TrainedModels/Pretrained_multiple_cancer_detection.pth \
  --device cpu \
  --output /scratch/project/tcr_ml/BertTCR/Results/PICA_GLIPH/${DATASET_ID}/${DATASET_ID}.tsv
