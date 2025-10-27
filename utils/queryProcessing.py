from pathlib import Path
from itertools import product
import re


class QueryProcessing:
    @staticmethod
    def queryParser(path: Path) -> dict[str, str]:
        path = path
        queriesDict = {}
        filePaths = sorted(path.glob('*.txt'))

        try:
            for filePath in filePaths:
                with open(filePath, 'r') as file:
                    for line in file:
                        queriesDict[line.strip()] = line.strip()
        except FileNotFoundError:
            print(f"Error: The file '{filePaths}' was not found.")
        except Exception as e:
            print(f"An error occurred: {e}")

        return queriesDict
    
    @staticmethod
    def queryCombinations(tokenizedQueries: dict[str, list[str]]) -> list[list[str]]:
        #This function can be implemented to generate combinations of query terms if needed
        tokenizedQueries = tokenizedQueries
        queryCombinationsList = []

        for tokenizedQuery in tokenizedQueries.values():
            n = len(tokenizedQuery)

            if n == 0:
                queryCombinationsList.append([])
                continue
            
            if n == 1:
                queryCombinationsList.append([tokenizedQuery[0]])
                continue

            queryVariations = []

            for ops in product(['AND', 'OR'], repeat=n-1):
                expression = []
                for i in range(n-1):
                    expression.append(tokenizedQuery[i])
                    expression.append(ops[i])
                expression.append(tokenizedQuery[-1])
                queryVariations.append(" ".join(expression))
            
            queryCombinationsList.append(queryVariations)

        return queryCombinationsList

    @staticmethod
    def searchAndEvaluate(queryCombinations: list[list[str]], invertedIndex: dict[str, list[str]]) -> list[dict[str, list[int]]]:
        
        def naturalSortKey(filename: str):
            text = filename
            return [int(token) if token.isdigit() else token.lower() for token in re.split(r'(\d+)', text)]
        
        queryCombinations = queryCombinations
        invertedIndex = invertedIndex
        searchResults = []

        for querySet in queryCombinations:
            querySetDict = {}
            for query in querySet:
                terms = query.split()
                resultSet = set()

                if not terms:
                    querySetDict[query] = []
                    continue

                # Initialize resultSet with the postings of the first term
                if terms[0] in invertedIndex:
                    resultSet = set(invertedIndex[terms[0]])
                else:
                    resultSet = set()

                # Process the rest of the terms
                i = 1
                while i < len(terms):
                    operator = terms[i]
                    term = terms[i + 1]

                    if term in invertedIndex:
                        termPostings = set(invertedIndex[term])
                    else:
                        termPostings = set()

                    if operator == 'AND':
                        resultSet &= termPostings
                    elif operator == 'OR':
                        resultSet |= termPostings

                    i += 2

                querySetDict[query] = sorted(resultSet, key=naturalSortKey)
            searchResults.append(querySetDict)
        return searchResults
