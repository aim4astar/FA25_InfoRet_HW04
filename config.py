#Storing all paths here
from pathlib import Path

class Config:
    documentsDirPath = Path("documents")
    stopWordsDirPath = Path("stopwords")
    specCharDirPath = Path("special_chars-queries/special-chars.txt")
    queriesPath = Path("queries")
    outputPath = Path("output/invertedIndex.json")