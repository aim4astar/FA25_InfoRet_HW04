from pathlib import Path
from .fileHandler import FileHandler

#Handle all printing operations such as course and student info, printing the index and document frequencies, and printing the file size of the saved index
class Printer:
    @staticmethod
    def printCourseInfo():
        print("=================== CSC790-IR Homework 03 ==============")
        print("First Name: Keshav")
        print("Last Name : Mishra")
        print("========================================================")
    
    @staticmethod
    def simplePrint(variable):
        print(variable)

    @staticmethod
    def printInvertedIndex(invertedIndex: dict[str, list[int]]):
        for term, docIDs in invertedIndex.items():
            print(f"{term}: {docIDs}")

    @staticmethod
    def printTermFrequencies(termFreq: dict[str, dict[str, int]]):
        print(f"Term Frequencies:")
        for docName, terms in termFreq.items():
            for term, freq in terms.items():
                print(f"{docName}: {term}: {freq}")

    @staticmethod
    def printCollectiveFrequencies(collectiveFreq: dict[str, int], topN: int):
        print(f"Top {topN} terms by collective frequency:")
        for term, freq in list(collectiveFreq.items())[:topN]:
            print(f"{term}: {freq}")
    
    @staticmethod
    def printFileSize(path: Path):
        size = FileHandler.getFileSize(path)
        print(f"Size of the inverted index file: {size} bytes OR {size / 1024:.2f} KB")
        print()

    @staticmethod
    def printSearchResults(queries: dict[str, str], searchResults: list[dict[str, list[int]]]):

        for index, querySetDict in enumerate(searchResults):
            print(f"\n=============== User Query {index + 1}: {list(queries.keys())[index]} ===============")
            for query, docIDs in querySetDict.items():
                print(f"=============== Results for: {query} ===============") 
                for docID in docIDs:
                    print(f"{docID}")
                if not docIDs:
                    print("No documents found.")
            print("=====================================================\n")