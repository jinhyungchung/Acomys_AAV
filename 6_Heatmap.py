import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sb
from textwrap import wrap

# Set the directories for the input and output data
INPUT_DIRECTORY = "/Volumes/GoogleDrive-114280326003799601810/My Drive/Gradinaru Lab/" \
                   "Python/NGS_XC_CL_Pipeline/4_Counts_Enhancment/SpinyMouse_Enhancement/"
OUTPUT_DIRECTORY = "/Volumes/GoogleDrive-114280326003799601810/My Drive/Gradinaru Lab/" \
                   "Python/NGS_XC_CL_Pipeline/5_Heatmap/"
# Set the names of the pool and nucleic acid type
POOL = "pool2"
NUCLEIC = "DNA"

# Set the color map for the heatmap
# cmap = sb.diverging_palette(230, 20, as_cmap=True)
cmap = "viridis"

# Construct the file name for the input data
FILE_NAME = f"{INPUT_DIRECTORY}{POOL}_{NUCLEIC}_enhancement.xlsx"
# Read the data from the Excel file
ENHANCEMENT_DF = pd.read_excel(FILE_NAME)

# Construct the file name for the output figure
OUTPUT_FILE = f"{OUTPUT_DIRECTORY}{POOL}_{NUCLEIC}_heatmap.tiff"

def plotHeatmap():
    # Set the "Capsid" column as the index of the DataFrame
    ENHANCEMENT_DF.index = ENHANCEMENT_DF["Capsid"]
    ENHANCEMENT_DF.drop("Capsid", axis=1, inplace=True)

    # Create a list to store the labels for the x-axis
    labels = []
    # Iterate through each label in the columns of the DataFrame
    for label in ENHANCEMENT_DF.columns:
        # If the label contains an ampersand, wrap the text and limit the number of lines to 2
        if "&" in label:
            wrapped_label = "\n".join(wrap(label, 10, break_long_words=False))
            wrapped_label_lines = wrapped_label.split("\n")
            if len(wrapped_label_lines) > 2:
                wrapped_label_lines[1] = wrapped_label_lines[1] + wrapped_label_lines[2]
                wrapped_label = "\n".join(wrapped_label_lines[:2])
        # If the label does not contain an ampersand, wrap the text normally
        else:
            wrapped_label = "\n".join(wrap(label, 10))
        # Add the wrapped label to the list of labels
        labels.append(wrapped_label)
    # Generate the heatmap with the modified x-axis labels
    ax = sb.heatmap(ENHANCEMENT_DF, cmap=cmap, xticklabels=labels)
    # Set the aspect ratio of the heatmap cells to 0.8
    ax.set_aspect(0.8)
    # Rotate the x-axis labels by 50 degrees
    plt.xticks(rotation=50)
    # Remove the y-axis label
    plt.ylabel("")
    # Adjust the bottom margin to make room for the x-axis labels
    plt.subplots_adjust(bottom=0.2)
    # Save the figure as a TIFF file with a resolution of 300 DPI
    plt.savefig(OUTPUT_FILE, format='tiff', dpi=300)
    # plt.show()

# Call the plotHeatmap function to generate and save the heatmap
plotHeatmap()