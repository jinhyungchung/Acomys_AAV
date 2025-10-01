# Plotting the average of normalized scores across biological replicates as a heatmap for visualization

# imports
import os
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Organ column names
organ_columns = [
    'Olfactory Bulb',
    'Cortex',
    'Midbrain',
    'Cerebellum & Brainstem',
    'Liver',
    'Small Intestine',
    'Large Intestine'
]

# Directory containing the normalized .csv files
input_dir = '/Volumes/Platinum/LRP6_NGS/13_NormalizedAcomys/DNA/RNA/'
output_dir = '/Volumes/Platinum/LRP6_NGS/15_Heatmaps/'
os.makedirs(output_dir, exist_ok=True)

# DataFrame to store cumulative sums and counts for averaging
average_df = pd.DataFrame()

# Process each .csv file in the input directory
for filename in os.listdir(input_dir):
    if filename.endswith('.csv'):
        file_path = os.path.join(input_dir, filename)

        # Read the normalized CSV file
        df = pd.read_csv(file_path)

        # Subset the DataFrame to contain only the organ columns, with "Capsid" as the index
        heatmap_data = df.set_index("Capsid")[organ_columns]

        # Accumulate data for average calculation
        if average_df.empty:
            # Initialize with the first file's values
            average_df = heatmap_data.copy()
            count_df = pd.DataFrame(1, index=heatmap_data.index, columns=heatmap_data.columns)  # Initialize count to 1
        else:
            # Add values to the cumulative sum
            average_df += heatmap_data
            count_df += 1

# Calculate the average by dividing the sum by the count
average_heatmap_data = average_df / count_df

# Set up the matplotlib figure for plotting
plt.figure(figsize=(10, 8))

# Generate a heatmap with seaborn for the average normalized scores
sns.heatmap(average_heatmap_data, cmap="viridis", annot=False, linewidths=0)

# Title and labels
plt.title('Average Normalized Organ Values Heatmap')
plt.xlabel('Organs')
plt.ylabel('Capsid Types')

# Save the heatmap
output_path = os.path.join(output_dir, 'average_normalized_RNA_heatmap.png')
plt.savefig(output_path, dpi=300, bbox_inches='tight')
plt.close()  # Close the plot to free memory

print(f"Average heatmap saved to {output_path}")