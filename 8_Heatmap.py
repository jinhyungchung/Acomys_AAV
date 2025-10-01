# Plotting the normalized score as a heatmap for visualization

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
input_dir = '/Volumes/Platinum/LRP6_NGS/13_NormalizedAcomys/DNA/DNA/'
output_dir = '/Volumes/Platinum/LRP6_NGS/14_Heatmaps/'
os.makedirs(output_dir, exist_ok=True)

# Lists to store all data for bar plot aggregation
all_data = []

# Process each .csv file in the input directory
for filename in os.listdir(input_dir):
    if filename.endswith('.csv'):
        file_path = os.path.join(input_dir, filename)

        # Read the normalized CSV file
        df = pd.read_csv(file_path)

        # Melt the DataFrame to long format for easier bar plot handling
        melted_df = df.melt(id_vars="Capsid", value_vars=organ_columns,
                            var_name="Organ", value_name="Normalized_Score")
        melted_df["File"] = filename  # Keep track of the file source

        # Append the data to the list
        all_data.append(melted_df)

# Concatenate all data
all_data_df = pd.concat(all_data)

# Calculate the mean values for the bar plot
mean_data_df = all_data_df.groupby(["Capsid", "Organ"])["Normalized_Score"].mean().reset_index()

# Set up the matplotlib figure for the heatmap
plt.figure(figsize=(10, 8))
average_heatmap_data = mean_data_df.pivot("Capsid", "Organ", "Normalized_Score")
sns.heatmap(average_heatmap_data, cmap="viridis", annot=False, linewidths=0)
plt.title('Average Normalized Organ Values Heatmap')
plt.xlabel('Organs')
plt.ylabel('Capsid Types')
heatmap_path = os.path.join(output_dir, 'average_normalized_heatmap.png')
plt.savefig(heatmap_path, dpi=300, bbox_inches='tight')
plt.close()
print(f"Average heatmap saved to {heatmap_path}")

# Plot bar graphs for each organ
for organ in organ_columns:
    plt.figure(figsize=(12, 6))

    # Bar plot of the mean values
    sns.barplot(data=mean_data_df[mean_data_df["Organ"] == organ],
                x="Capsid", y="Normalized_Score", color="lightblue", ci=None)

    # Overlay individual data points
    sns.stripplot(data=all_data_df[all_data_df["Organ"] == organ],
                  x="Capsid", y="Normalized_Score", color="black", alpha=0.6, jitter=True)

    plt.title(f'Normalized Scores for {organ}')
    plt.ylabel('Normalized Score')
    plt.xlabel('Capsid Types')

    # Save the plot
    barplot_path = os.path.join(output_dir, f'{organ}_normalized_scores_barplot.png')
    plt.savefig(barplot_path, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"Bar plot saved for {organ} to {barplot_path}")