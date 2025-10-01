# merge input barcode pool dataframe (given as a .csv file, here listed as "Spiny_Mouse_Barcode_Map.csv"

import pandas as pd
import os

#define directories
countsDirectory = "/Volumes/Platinum/LRP6_NGS/1_Counts_Acomys_010624/"
poolLocation = "/Volumes/Platinum/LRP6_NGS/SpinyMouse_Barcode_Map.csv"
outputDirectory = "/Volumes/Platinum/LRP6_NGS/2_Cleaned&Collaped_110624/"
poolDF = pd.read_csv(poolLocation)
poolDF["DNA_sequence"] = poolDF["DNA_sequence"].str.upper()

def main():
    for file in os.listdir(countsDirectory):
        fileDf = pd.read_csv(countsDirectory + file)
        newFile = pd.merge(poolDF, fileDf, on="DNA_sequence")
        # fileName = file.removesuffix(".csv")
        # fileName = fileName + ".xlsx"
        newFile.to_csv(outputDirectory + file)
        # newFile.to_excel(outputDirectory + fileName)
    print("done")
main()