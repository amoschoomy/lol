import os
import pandas as pd

input_dir = "/scratch/project/tcr_ml/BertTCR/Results/PICA_GLIPH"  # Change this to your directory
output_file = "accumulated_merged_batch_results.csv"

all_dataframes = []

for root, dirs, files in os.walk(input_dir):
    for file in files:
        if file.endswith("merged_batch_results.csv"):
            filepath = os.path.join(root, file)
            subdir_name = os.path.basename(root)

            df = pd.read_csv(filepath)

            if 'Sample' in df.columns:
                df['Sample'] = f"{subdir_name}_" + df['Sample'].astype(str)
            else:
                print(f"'Sample' column not found in {filepath}, skipping.")
                continue

            all_dataframes.append(df)

# Concatenate all dataframes
if all_dataframes:
    result_df = pd.concat(all_dataframes, ignore_index=True)
    result_df.to_csv(output_file, index=False)
    print(f"Accumulated CSV saved to {output_file}")
else:
    print("No matching CSV files found.")
