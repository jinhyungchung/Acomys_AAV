# Renames all files in directory to be compatible with processing

# imports
import os

# define 'directory' for where your fastq.gz files are
directory = '/Volumes/Platinum/Pull_Down_NGS_Data/0_RawData/pooled_raw_data/'

# creates paths variable "paths" that helps define the names to rename
paths = (os.path.join(root, filename)
        for root, _, filenames in os.walk(
    directory)
        for filename in filenames)


for path in paths:
    # the '#' in the example below will be replaced by the '-' in the filenames in the directory
    if "_R1" in path:
        newname = path.replace('_R1', '_R1_001')
        if newname != path:
            os.rename(path, newname)
    elif "_R2" in path:
        newname = path.replace('_R2', '_R2_001')
        if newname != path:
            os.rename(path, newname)
