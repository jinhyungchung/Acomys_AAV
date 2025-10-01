# Calculates the "fold cahnge" as defined by "Enrichment score of engineered capsid in tissue / enrichment score of AAV9 in tissue"

# define imports
import os
import pandas as pd

# Organ column names in the specific order
organ_columns = [
    'Olfactory Bulb',
    'Cortex',
    'Midbrain',
    'Cerebellum & Brainstem',
    'Liver',
    'Small Intestine',
    'Large Intestine'
]

# Define the desired Capsid order
capsid_order = ["PHP.eB", "CAP-B10", "CAP-B22", "CAPMaC", "X1.1", "MaCPNS1", "MaCPNS2"]

# Input and output directories
input_dir = f'/Volumes/Platinum/LRP6_NGS/12_MergedAcomys/DNA/'
output_dir = f'/Volumes/Platinum/LRP6_NGS/13_NormalizedAcomys/DNA/'
os.makedirs(output_dir, exist_ok=True)

# Process each .csv file in the input directory
for filename in os.listdir(input_dir):
    if filename.endswith('.csv'):
        file_path = os.path.join(input_dir, filename)

        # Read the merged CSV file
        df = pd.read_csv(file_path)

        # Find the row where Capsid is "AAV9"
        aav9_row = df[df["Capsid"] == "AAV9"]

        # If the AAV9 row is found, proceed with normalization
        if not aav9_row.empty:
            # Get the AAV9 values for each organ column
            aav9_values = aav9_row.iloc[0][organ_columns]

            # Normalize each organ column by dividing by AAV9 values
            for organ in organ_columns:
                df[organ] = df[organ] / aav9_values[organ]

            # Drop the "AAV9" row from the DataFrame
            df = df[df["Capsid"] != "AAV9"]

            # Set the Capsid column as a categorical type with the specific order
            df["Capsid"] = pd.Categorical(df["Capsid"], categories=capsid_order, ordered=True)

            # Sort the DataFrame by the Capsid column based on the specified order
            df = df.sort_values("Capsid").reset_index(drop=True)

            # Save the updated DataFrame to the output directory
            output_path = os.path.join(output_dir, filename)
            df.to_csv(output_path, index=False)
            print(f"Normalized data saved for {filename} to {output_path}")
        else:
            print(f"No AAV9 row found in {filename}, skipping normalization")