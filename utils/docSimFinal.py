from utils.docsCompareOPT import computeVectors, computeTopKSimilarPairs
from utils.docsCompareOPT import computeVectors as computeVectorsOPT, computeTopKSimilarPairs as computeTopKSimilarPairsOPT


def docSimFinal(newInvertedIndex: dict[str, dict[str, int]], collectiveFreq: dict[str, int]) -> None:

    k = int(input("How many top similar document pairs would you like to display?(1-20): \n"))


    docIDs, tfVectors, tf_idfVectors, wf_idfVectors, idf, vocabLen = computeVectorsOPT(newInvertedIndex)

    print(f"\nTotal unique terms in vocabulary: {vocabLen}")

    print(f"\nThe top 10 most frequent words are:")
    for term, freq in list(collectiveFreq.items())[:10]:
        print(f"{term}: {freq}")

    print("\n================= Document Similarity Results ================")

    topKSimilarPairsTF = computeTopKSimilarPairsOPT(tfVectors, docIDs, k=k)
    topKSimilarPairsTFIDF = computeTopKSimilarPairsOPT(tf_idfVectors, docIDs, k=k)
    topKSimilarPairsWFIDF = computeTopKSimilarPairsOPT(wf_idfVectors, docIDs, k=k)

    print("\n1. Using TF:")
    for d1, d2, sim in topKSimilarPairsTF:
        print(f"{d1}, {d2} with similarity of {sim:.2f}")

    print("\n2. Using TF-IDF:")
    for d1, d2, sim in topKSimilarPairsTFIDF:
        print(f"{d1}, {d2} with similarity of {sim:.2f}")

    print("\n3. Using WF-IDF:")
    for d1, d2, sim in topKSimilarPairsWFIDF:
        print(f"{d1}, {d2} with similarity of {sim:.2f}")