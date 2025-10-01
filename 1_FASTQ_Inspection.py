# FASTQ Inspection
# Perform this code initially to look through your NGS results and select where is your variable sequence (barcode)

# Imports
import os

from pepars.analysis import sequencing_reads as sequencing_reads_analysis
from pepars.analysis import DNA as DNA_analysis
from pepars.fileio import fileio

from pepars.plotting import plotting
# plotting.init_notebook_mode()
from pepars.plotting import DNA as DNA_plotting

# Download example FASTQ data for testing
#REMOTE_FILE_URL = "https://caltech.box.com/shared/static/5a1zi1pawtn1x15tupr1pub01wqa5kfg.gz"
## FASTQ_FILE_PATH = os.path.join("C:\\Users\\chenx\\Dropbox\\PhD Start\\Library relevant\\car4 in vitro R1\\raw", "vitroVirus_S28_L001_R1_001.fastq.gz")

# This downloads the file, but only if it doesn't already exist
#fileio.download_remote_file(REMOTE_FILE_URL, FASTQ_FILE_PATH)


# Get the distribution of nucleotides in this FASTQ file
inputDirectory = "/Volumes/Platinum/LRP6_NGS/0_Acomys_RawData/"
fileName = "A3_S2_L001_R1_001.fq.gz"
nucleotide_distribution = sequencing_reads_analysis.get_nucleotide_distribution(inputDirectory + fileName)

# Plot the distribution of nucleotides
DNA_plotting.plot_nucleotide_prevalence_bar_chart(nucleotide_distribution, interactive=True)

# Get an estimate of the template from this FASTQ file

# How prevalent a nucleotide must be in order to be considered part of the template
PERCENTILE_THRESHOLD = 0.1

estimated_template = DNA_analysis.get_template_from_nucleotide_distribution(nucleotide_distribution,
                                                                            percentile_threshold=PERCENTILE_THRESHOLD)

print("Estimated template is:")
print(estimated_template)


