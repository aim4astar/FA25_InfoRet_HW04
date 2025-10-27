import os
import json
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor

#Handles file operations such as reading the documents(text files) and stop words, saving the index to a file, and also getting the file size
class FileHandler:
    def __init__(self, documentsDir: Path, stopWordsDir: Path, specCharsDir: Path, outputPath: Path):
        self.documentsDir = documentsDir
        self.stopWordsDir = stopWordsDir
        self.specCharsDir = specCharsDir
        self.outputPath = outputPath
    
    def readFiles(self) -> dict[str, str]:
        fileContentDict = {}
        filePaths = sorted(self.documentsDir.glob('*.txt'))

        def readFile(filePath: Path) -> tuple[str, str]:
            with filePath.open('r', encoding='utf-8') as file:
                content = file.read()

            return (filePath.stem.replace('_', ' '), content)

        with ThreadPoolExecutor(max_workers=8) as executor:
            for docName, content in executor.map(readFile, filePaths):
                fileContentDict[docName] = content


        return fileContentDict

    def loadStopWords(self) -> list[str]:
        stopWordsArray = []
        for filePath in self.stopWordsDir.glob('*.txt'):
            with filePath.open('r', encoding = 'utf-8') as file:
                content = file.read()
                content = content.splitlines()
                stopWordsArray.extend(content)

        return stopWordsArray

    def loadSpecialChars(self) -> list[str]:
        specialCharsArray = []
        filePath = self.specCharsDir

        try:
            with open(filePath, 'r') as file:
                for line in file:
                    specialCharsArray.extend(line.strip())
        except FileNotFoundError:
            print(f"Error: The file '{filePath}' was not found.")
        except Exception as e:
            print(f"An error occurred: {e}")

        return specialCharsArray

    def saveInvertedIndex(self, invertedIndex: dict[str, list[str]]):
        os.makedirs(self.outputPath.parent, exist_ok=True)
        with self.outputPath.open('w', encoding='utf-8') as file:
            json.dump(invertedIndex, file, indent=4)
    
    @staticmethod
    def getFileSize(filePath: Path) -> int:
        return os.path.getsize(filePath)
    
    def loadOutputFile(self) -> dict[str, list[int]]:
        with self.outputPath.open('r', encoding='utf-8') as file:
            data = json.load(file)
        return data