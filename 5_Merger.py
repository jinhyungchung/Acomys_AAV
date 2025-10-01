import os
import pandas as pd

dataType = "DNA"

# Mapping of organ letters to names

organ_mapping = {
    'A': 'Olfactory Bulb',
    'B': 'Cortex',
    'C': 'Midbrain',
    'D': 'Cerebellum & Brainstem',
    'E': 'Liver',
    'F': 'Small Intestine',
    'G': 'Large Intestine'
}

# Directory containing DNA and RNA subdirectories
base_dir = '/Volumes/Platinum/LRP6_NGS/11.1_NewEnrichAcomys/' + dataType + "/"

# Find all CSV files in DNA and RNA subdirectories
all_files = []
for subdir, _, files in os.walk(base_dir):
    for file in files:
        if file.endswith('.csv'):
            all_files.append(os.path.join(subdir, file))

# Group files by their numeric identifier (animal number)
# NOTE: Animal numbers 3-5 are biological replicates of different animals for DNA samples,
# and animal numbers 6-8 are biological replicates (from the same animals,
# respectively, as animals 3-5) for reverse transcribed RNA samples.
file_groups = {}
for file_path in all_files:
    filename = os.path.basename(file_path)
    organ, animal = filename[0], filename[1:-4]  # e.g., "A3" -> "A" and "3"
    if animal not in file_groups:
        file_groups[animal] = []
    file_groups[animal].append((organ, file_path))

# Function to merge dataframes based on DNA_sequence and Enrichment_Score
def merge_files(file_list):
    merged_df = pd.DataFrame()
    first_file = True  # Flag to track the first file for including "Capsid"

    for organ, file_path in file_list:
        # Include "Capsid" only for the first file
        usecols = ["DNA_sequence", "Enrichment_Score"]
        if first_file:
            usecols = ["Capsid", "DNA_sequence", "Enrichment_Score"]

        # Read the CSV file
        df = pd.read_csv(file_path, usecols=usecols)

        # Rename the 'Enrichment_Score' column to only include the organ name
        organ_name = organ_mapping.get(organ, f'Organ_{organ}')
        df.rename(columns={"Enrichment_Score": organ_name}, inplace=True)

        # Merge with the main DataFrame
        if merged_df.empty:
            merged_df = df
        else:
            merged_df = pd.merge(merged_df, df, on="DNA_sequence", how="outer")

        first_file = False  # After the first file, exclude "Capsid"

    # Define the final column order: first 'Capsid' and 'DNA_sequence', then organ columns in the specified order
    organ_columns = [organ_mapping[key] for key in organ_mapping if organ_mapping[key] in merged_df.columns]
    column_order = ["Capsid", "DNA_sequence"] + organ_columns
    merged_df = merged_df.reindex(columns=column_order)

    return merged_df

# Process each group and save the merged data
output_dir = '/Volumes/Platinum/LRP6_NGS/12_MergedAcomys/' + dataType + "/"
os.makedirs(output_dir, exist_ok=True)

for animal, file_list in file_groups.items():
    merged_df = merge_files(file_list)
    output_path = os.path.join(output_dir, f"animal_{animal}_merged.csv")
    merged_df.to_csv(output_path, index=False)
    print(f"Merged data for animal {animal} saved to {output_path}")