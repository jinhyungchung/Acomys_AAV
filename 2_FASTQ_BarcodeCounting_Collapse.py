# FASTQ Barcode counting & collapse
# Count how many instances of a given barcode is found in the variable region
# Imports
import os
import pandas as pd
from pepars.utils import Illumina_FASTQ_File_Set
from pepars.utils import DNA as DNA_utils
from pepars.utils import FASTQ as FASTQ_utils
from pepars.analysis import DNA as DNA_analysis

NUM_TOP_BARCODES_TO_PRINT = 10
print("Starting Script 2_FASTQ_BarcodeCounting_Collapse.py")
fileDirectory = "/Volumes/Platinum/LRP6_NGS/0_Acomys_RawData/"
os.chdir(fileDirectory)
outputDirectory = "/Volumes/Platinum/LRP6_NGS/1_Counts_Acomys_Redone_010624/"
# remember to change sample name to include L001 as example "YM1_S2_L001_R2_001.fastq"

## how to copy multiple file names together https://www.youtube.com/watch?v=sTud-iSfoZA

# create a list of all file names without the shared suffix
sample_names = ['A3',
                'A4',
                'A5',
                'A6',
                'A7',
                'A8',
                'B3',
                'B4',
                'B5',
                'B6',
                'B7',
                'B8',
                'C3',
                'C4',
                'C5',
                'C6',
                'C7',
                'C8',
                'D3',
                'D4',
                'D5',
                'D6',
                'D7',
                'D8',
                'E3',
                'E4',
                'E5',
                'E6',
                'E7',
                'E8',
                'F3',
                'F4',
                'F5',
                'F6',
                'F7',
                'F8',
                'G3',
                'G4',
                'G5',
                'G6',
                'G7',
                'G8',
                'H3']

sample_names_str = []

# print update for user user
print("opening all files")
for sampleName in sample_names:
    sample_names_str.append(str(sampleName))

index = 0

for sample in sample_names_str:
    print("Starting analysis on " + sample)
    file_set = Illumina_FASTQ_File_Set(fileDirectory, sample)

    barcode_counts = {}

    for sequences in file_set.get_sequence_iterator():

        ## index number below is found by using FASTQ_inspection to locate NNK, start with 0, here it is 31 plus 21 mer

        barcode = sequences[0][26:26 + 20]

        if barcode not in barcode_counts:
            barcode_counts[barcode] = 1
        else:
            barcode_counts[barcode] += 1

    sorted_barcode_counts = [(barcode, count) for barcode, count in
                             sorted(barcode_counts.items(), key=lambda x: x[1], reverse=True)]

    for i in range(NUM_TOP_BARCODES_TO_PRINT):
        print("%s: %i" % (sorted_barcode_counts[i][0], sorted_barcode_counts[i][1]))
    print("finished analysis on " + sample)
    file_set.close()

    collapsed_barcode_counts = DNA_analysis.collapse_similar_sequences([(x, y) for x, y in barcode_counts.items()])
    sorted_collapsed_barcode_counts = [(barcode, count) for barcode, count in
                                       sorted(collapsed_barcode_counts, key=lambda x: x[1], reverse=True)]
    # sorted_collapsed_barcode_counts
    ## export file folder

    outfilename = outputDirectory + sample + "_counts" + ".csv"

    df = pd.DataFrame(sorted_collapsed_barcode_counts, columns=['DNA_sequence', 'counts'])
    df.to_csv(outfilename, index=False)

    print(index)
    index += 1
