from collections import Counter, defaultdict
import re

#Indexer class to build an inverted index and document frequency dictionary
class Indexer:
    def __init__(self):
        self.index = defaultdict(lambda: defaultdict(int))
        self.collectiveFreq = defaultdict(int)

#Build the inverted index and document frequency dictionary--sorting the terms alphabetically and by frequency for the document frequency dictionary
    def buildIndex(self, tokenizedDoc: dict[str, list[str]]) -> dict[str, dict]:

        def naturalSortKey(filename: str):
            text = filename
            # Split the text into components and convert to integers where possible
            return [int(token) if token.isdigit() else token.lower() for token in re.split(r'(\d+)', text)]

        sortedCollectiveFreq = Counter()

        for docName, tokens in tokenizedDoc.items():
            termFreq = Counter(tokens)
            for token, freq in termFreq.items():
                self.index[token][docName] = freq
                self.collectiveFreq[token] += freq

        #Sorts the document IDs for each token in natural order
        for token, docDict in self.index.items():
            self.index[token] = dict(sorted(docDict.items(), key=lambda item: naturalSortKey(item[0]))) # type: ignore


        #Sorts the tokens in natural order
        sortedTerms = sorted(self.index.keys(), key=naturalSortKey)

        sortedCollectiveFreq = dict(sorted(self.collectiveFreq.items(), key=lambda item: item[1], reverse=True))

        result = {
                    "index": {term: self.index[term] for term in sortedTerms},
                    "collectiveFreq": {term: self.collectiveFreq[term] for term in sortedCollectiveFreq},
                }
        
        return result

        
