#!/usr/bin/env python3 

# Input Filename of file stored by Voting_Topic_Class returns list of 3 pieces of data
def voting_importer(file):
    
    try:
        with open (file) as f:

            text_arr = f.readlines()
            data = []
            for i in range(0, 3):
                data.append((text_arr[i].split(": "))[1].strip())

        return(data)

    except:
        return("Failed to extract Data")

#print(voting_importer("./Voting_Data/test.txt"))
