str1 = """The classic data of bioinformatics include DNA sequences of genes or full genomes; amino acid
sequences of proteins; and three-dimensional structures of proteins, nucleic acids and protein–nucleic acid
complexes. Additional “-omics” data streams include: transcriptomics, the pattern of RNA synthesis from DNA;
proteomics, the distribution of proteins in cells; interactomics, the patterns of protein-protein and protein–nucleic
acid interactions; and metabolomics, the nature and traffic patterns of transformations of small molecules by the
biochemical pathways active in cells. In each case there is interest in obtaining comprehensive, accurate data for
particular cell types and in identifying patterns of variation within the data. For example, data may fluctuate
depending on cell type, timing of data collection (during the cell cycle, or diurnal, seasonal, or annual
variations), developmental stage, and various external conditions. Metagenomics and metaproteomics extend
these measurements to a comprehensive description of the organisms in an environmental sample, such as in
a bucket of ocean water or in a soil sample."""



#find the length of the string str1
print("The length of str1 is", len(str1))

#count the number of times the synthesis word present in str1
print("The count of synthesis in the str1 : ",str1.count("synthesis"))

#count the number of times 'the' word present in str1
print("The count of the in the str1 : ",str1.count("the"))

#find whether the word "synthesis" is there in the str1
if "synthesis" in str1:
    print("synthesis is there in str1")
else:
    print("synthesis is not there in str1")

    
#find whether the word "protein" is not there in the str1
if "protein" not in str1:
    print("protein is not there in str1")
else:
    print("protein is there in str1")

    

str2 = "Biological changes"

#Get characters from position 8 to 14(14 is included), slicing
print("characters from position 8 to 14 :",str2[8:15])
      
#Get the characters from start to position 10(10 not included)
print("characters from position 0 to 10 :",str2[:10])

#Get the characters from 10 to end
print("characters from position 10 to end :",str2[10:])

#Get the characters 'logic' using negative indexing
print("characters logic :",str2[-15:-10])

#Convert the str2 to upper case
print("Upper case :",str2.upper())

#Convert the str2 to lower case
print("Upper case :",str2.lower())

#Replace the strings "logical" with "informatical"
print("Replaced string :",str2.replace("logical","informatical"))

str3 = "Cre,den,ce ,Geno,mics"

#split the str3 with ,
print("Splitted strings : ",str3.split(","))

#concatenate str2 and str3
print("Concatenation of str2 and str3 : ",str2+str3)

#find the position of the string Geno in str3
print("The position of Geno in str3 is : ",str3.find("Geno"))








