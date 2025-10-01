# Calculates the "enrichment score" as defined by "counts of viral varcode in tissue / count of viral barcode in pooled library"

# define imports
import pandas as pd
import os

# define directories
inputDirectory = '/Volumes/Platinum/LRP6_NGS/2_Cleaned_Acomys/'
outputDirectory = '/Volumes/Platinum/LRP6_NGS/e3_NewEnrichment/DNA/'

fillna_option = True  # Set this to True if you want to fill null values with 0
libraryInput = 'H3_counts'
libraryInputDf = pd.read_csv(inputDirectory + libraryInput + '.csv')
libraryInputDf["DNA_sequence"] = libraryInputDf["DNA_sequence"].str.upper()

# libraryInputDf.rename(columns={'counts': 'input_counts'}, inplace=True)
# libraryInputDf.drop(columns=['Protein_sequence'], inplace=True)
# libraryInputDf.drop(columns=['Transgene'], inplace=True)

for file in os.listdir(inputDirectory):
    if file.endswith(".csv"):  # Ensure you're processing only CSV files
        print('Analyzing', file)
        fileDf = pd.read_csv(os.path.join(inputDirectory, file))
        fileDf.rename(columns={'counts': 'sample_counts'}, inplace=True)
        fileDf.drop(columns=['Transgene'], inplace=True)
        fileDf.drop(columns=['Capsid'], inplace=True)
        # Merge the two DataFrames on the "DNA_sequence" column
        merged_df = pd.merge(libraryInputDf, fileDf, on='DNA_sequence', how='inner')
        if fillna_option:
            merged_df.fillna(0, inplace=True)

        # Add 1 to both "input_counts" and "sample_counts" before calculating Enrichment Score
        # merged_df['input_counts'] += 1
        # merged_df['sample_counts'] += 1

        merged_df["Enrichment_Score"] = merged_df['sample_counts'] / merged_df['counts']

        # Sort the DataFrame based on descending "Enrichment_Score"
        merged_df.sort_values(by='Enrichment_Score', ascending=False, inplace=True)
        print(merged_df)

        # Save the merged and sorted DataFrame to the output directory
        merged_df.to_csv(os.path.join(outputDirectory, file), index=False)
