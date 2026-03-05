import pandas as pd

# Load TSV
df = pd.read_csv("/scratch/project/tcr_ml/BertTCR/Results/theragen/theragen.tsv", sep="\t")

# Extract sample ID (Sample_1, Sample_2, etc.)
df["Sample_ID"] = df["Sample"].str.extract(r"(Sample_\d+)")

# Aggregate
result = (
    df.groupby("Sample_ID")
      .agg(
          Average_Probability=("Probability", "mean"),
          Num_Batches=("Probability", "count")
      )
      .reset_index()
)

# Save CSV
result.to_csv("/scratch/project/tcr_ml/BertTCR/Results/theragen/theragen_result.csv", index=False)

print(result)