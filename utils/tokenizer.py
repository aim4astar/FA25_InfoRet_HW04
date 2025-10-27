import nltk as nk

#Tokenizer class to tokenize, remove stop words from documents, and normalize the tokens using stemming and case removal
class Tokenizer:
    def __init__(self, stopWords: list[str], specialChars: list[str]):
        self.stopWords = stopWords
        self.specialChars = specialChars
        self.stemmer = nk.PorterStemmer()

    def tokenize(self, documents: dict[str, str]) -> dict[str, list[str]]:
        tokenizedDocuments = {}
        for docName, docText in documents.items():
            #Tokenize
            tokens = nk.word_tokenize(docText)

            cleanedTokens = []
            for token in tokens:
                token = token.lower()

                token = ''.join(char for char in token if char.isalnum())

                if token in self.stopWords or token in self.specialChars or token == '':
                    continue

                token = self.stemmer.stem(token)

                cleanedTokens.append(token)
            
            tokenizedDocuments.update({docName: cleanedTokens})
        
        return tokenizedDocuments