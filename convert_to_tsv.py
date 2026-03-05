import pandas as pd
import os

# Define input and output directories
INPUT_DIR = "/scratch/project/tcr_ml/iCanTCR/gnn_benchmarking_data_clonal_freq/theragen"
OUTPUT_DIR = "/scratch/project/tcr_ml/BertTCR/theragen"

def convert_csv_to_tsv(input_dir, output_dir):
    for root, _, files in os.walk(input_dir):
        for file in files:
            if file.endswith('.csv'):
                input_file_path = os.path.join(root, file)
                
                # Determine the relative path and corresponding output directory
                relative_path = os.path.relpath(root, input_dir)
                output_subdir = os.path.join(output_dir, relative_path)
                os.makedirs(output_subdir, exist_ok=True)

                output_file_path = os.path.join(output_subdir, file.replace('.csv', '.tsv'))

                try:
                    df = pd.read_csv(input_file_path)
                    df = df.rename(columns={
                        'AA_seq': 'TCR',
                        'CloneFreq': 'Abundance'
                    })
                    df.to_csv(output_file_path, sep='\t', index=False)
                    print(f"Converted '{input_file_path}' → '{output_file_path}' ({len(df)} records)")
                except Exception as e:
                    print(f"Error processing '{input_file_path}': {str(e)}")

if __name__ == "__main__":
    convert_csv_to_tsv(INPUT_DIR, OUTPUT_DIR)
