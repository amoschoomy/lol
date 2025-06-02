import pandas as pd
from collections import defaultdict
from pathlib import Path

def process_tsv_batches(file_path):
    """
    Read and process a TSV file to merge batches and calculate average probabilities.
    
    Args:
        file_path (Path): Path to the TSV file
    
    Returns:
        pandas.DataFrame: Processed data with merged batches and average probabilities
    """
    try:
        df = pd.read_csv(file_path, sep='\t')
    except Exception as e:
        print(f"Error reading file {file_path}: {e}")
        return None

    sample_data = defaultdict(list)
    
    for _, row in df.iterrows():
        base_sample = row['Sample'].split('_batch_')[0]
        sample_data[base_sample].append(row['Probability'])
    
    results = []
    for sample, probabilities in sample_data.items():
        results.append({
            'Sample': sample,
            'Average_Probability': sum(probabilities) / len(probabilities),
            'Number_of_Batches': len(probabilities)
        })
    
    result_df = pd.DataFrame(results)
    result_df = result_df.sort_values('Sample')
    result_df['Average_Probability'] = result_df['Average_Probability'].round(4)
    
    return result_df

def main():
    # Base directory to start searching for .tsv files
    base_dir = Path('/scratch/project/tcr_ml/BertTCR/Results/PICA_GLIPH')
    
    # Recursively find all .tsv files
    tsv_files = list(base_dir.rglob('*.tsv'))
    
    if not tsv_files:
        print("No TSV files found.")
        return
    
    for file_path in tsv_files:
        print(f"Processing: {file_path}")
        results = process_tsv_batches(file_path)
        
        if results is not None:
            output_file = file_path.with_name(file_path.stem + '_merged_batch_results.csv')
            results.to_csv(output_file, index=False)
            print(f"Saved to: {output_file}\n")

if __name__ == "__main__":
    main()
