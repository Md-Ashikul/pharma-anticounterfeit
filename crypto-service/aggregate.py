import os
import glob
import pandas as pd

# 1. Point to the directory where your benchmark results are saved
results_dir = os.path.join(os.path.dirname(__file__), "benchmark-results")
csv_files = glob.glob(os.path.join(results_dir, "operations-*.csv"))

print(f"📊 Found {len(csv_files)} benchmark files to aggregate...")

if not csv_files:
    print("❌ No benchmark CSV files found! Check your results directory path.")
    exit()

all_data = []

# 2. Read and combine all CSV files safely
for file in csv_files:
    try:
        df = pd.read_csv(file)
        all_data.append(df)
    except Exception as e:
        print(f"⚠️ Skipping damaged or empty file {os.path.basename(file)}: {e}")

# Merge everything into one giant dataset
master_df = pd.concat(all_data, ignore_index=True)

# 3. Data Cleaning
# Ignore rows where operations were skipped or errored out due to lack of funds
clean_df = master_df[master_df['Status'] == 'ok'].copy()

# Clean up formatting placeholders ("—") so Python treats them as numbers
metrics = ['Gas used', 'Fee (ETH)', 'Fee (USD)', 'Latency (ms)']
for metric in metrics:
    if metric in clean_df.columns:
        clean_df[metric] = pd.to_numeric(clean_df[metric].astype(str).str.replace('—', ''), errors='coerce')

# 4. Process and Calculate Averages
# Group by network and operation name to get clean metrics
summary_df = clean_df.groupby(['Network', 'Operation']).agg({
    'Gas used': 'mean',
    'Fee (ETH)': 'mean',
    'Fee (USD)': 'mean',
    'Latency (ms)': 'mean',
    'Status': 'count' # This keeps track of how many successful samples were used
}).rename(columns={'Status': 'Sample Size (N)'}).reset_index()

# 5. Format values cleanly for your academic paper layout
summary_df['Gas used'] = summary_df['Gas used'].round(0).astype('Int64')
summary_df['Fee (ETH)'] = summary_df['Fee (ETH)'].apply(lambda x: f"{x:.4e}" if pd.notnull(x) else "—")
summary_df['Fee (USD)'] = summary_df['Fee (USD)'].round(6)
summary_df['Latency (ms)'] = summary_df['Latency (ms)'].round(1)

# Sort logically by network then operation sequence
summary_df = summary_df.sort_values(by=['Network', 'Operation'], ascending=[False, True])

# 6. Output the results
print("\n" + "="*80)
print("              🔬 ACADEMIC MASTER AVERAGES FINAL REPORT              ")
print("="*80)
print(summary_df.to_string(index=False))
print("="*80)

# Save the final consolidated table so you can drag it straight into Excel/LaTeX
output_path = os.path.join(results_dir, "master_consolidated_averages.csv")
summary_df.to_csv(output_path, index=False)
print(f"\n🎉 Successfully saved master averages to:\n👉 {output_path}\n")