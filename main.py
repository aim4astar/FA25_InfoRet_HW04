from utils.docSimFinal import docSimFinal
from utils.fileHandler import FileHandler
from utils.tokenizer import Tokenizer
from utils.printer import Printer
from utils.indexer import Indexer
from utils.queryProcessing import QueryProcessing
from config import Config
from datetime import datetime
import os


def main():
    startTime = datetime.now()
    current_time = startTime.strftime("%H:%M:%S")

    Printer.printCourseInfo()
    print()

    #Load documents and stop words
    fileClassInstance = FileHandler(Config.documentsDirPath, Config.stopWordsDirPath, Config.specCharDirPath, Config.outputPath)
    documentsDict = fileClassInstance.readFiles()
    stopWordsArray = fileClassInstance.loadStopWords()
    specialCharsArray = fileClassInstance.loadSpecialChars()


    #Tokenize documents
    tokenizer = Tokenizer(stopWordsArray, specialCharsArray)
    tokenizedTextDict = tokenizer.tokenize(documentsDict)


    #Build inverted index
    indexer = Indexer()
    result = indexer.buildIndex(tokenizedTextDict)
    invertedIndex = result["index"]
    collectiveFreq = result["collectiveFreq"]


    #Saving the inverted index to a file
    if (fileClassInstance.saveInvertedIndex(invertedIndex) != None):
        print("Error saving inverted index.") 
    
    #Loading the inverted index from the file and verifying it matches the original index
    if (fileClassInstance.loadOutputFile() != invertedIndex):
        print("Error: Loaded inverted index does not match the original index.")
    

    #Processing user queries
    queriesProcessingInstance = QueryProcessing()
    queriesDict = queriesProcessingInstance.queryParser(Config.queriesPath)

    queryTokenizer = Tokenizer(stopWordsArray, specialCharsArray)
    tokenizedQueriesDict = queryTokenizer.tokenize(queriesDict)

    print(f"{tokenizedQueriesDict}")

    #HW02: Generating query combinations and searching
    # queryCombinationsArray = queriesProcessingInstance.queryCombinations(tokenizedQueriesDict)
    # searchResults = queriesProcessingInstance.searchAndEvaluate(queryCombinationsArray, invertedIndex)


    #Create new inverted index with term frequencies
    # newInvertedIndex = newIndex(invertedIndex)


    #HW03: Document Similarity Computation and Display
    # docSimFinal(newInvertedIndex, collectiveFreq)

    


    endTime = datetime.now()
    totalTime = endTime - startTime

    print(f"\nTotal time taken: {totalTime}")

if __name__ == "__main__":
    main()
