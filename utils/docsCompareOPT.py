import math
import numpy as np
from multiprocessing import Pool, cpu_count
from scipy import sparse
from sklearn.preprocessing import normalize


#Helper for computing one term’s column in the sparse matrices
def computeTermColumn(args):
    term, docs, termID, idfValue, docIndex, N = args
    # Sparse column data
    rows, data_tf, data_tfidf, data_wfidf = [], [], [], []

    for docID, tf in docs.items():
        i = docIndex[docID]
        rows.append(i)
        data_tf.append(float(tf))
        data_tfidf.append(float(tf) * idfValue)
        wf = 1 + math.log10(tf) if tf > 0 else 0.0
        data_wfidf.append(wf * idfValue)

    col = np.full(len(rows), termID, dtype=int)
    return rows, col, data_tf, data_tfidf, data_wfidf


def computeVectors(index: dict[str, dict[str, int]]):
    allDocs = sorted({doc for docs in index.values() for doc in docs.keys()})
    vocab = sorted(index.keys())

    N = len(allDocs)
    V = len(vocab)

    docIndex = {docID: i for i, docID in enumerate(allDocs)}
    termIndex = {term: j for j, term in enumerate(vocab)}

    df = np.array([len(index[term]) for term in vocab])
    idf = np.log10(N / (df + 1e-10))  # Adding a small constant to avoid division by zero

    args = [(term, index[term], termIndex[term], idf[termIndex[term]], docIndex, N) for term in vocab]

    # Parallel column computation
    with Pool(processes=cpu_count()) as pool:
        results = pool.map(computeTermColumn, args, chunksize=50)


    rows_tf, cols_tf, data_tf = [], [], []
    rows_tfidf, cols_tfidf, data_tfidf = [], [], []
    rows_wfidf, cols_wfidf, data_wfidf = [], [], []

    for r, c, tf, tfidf, wfidf in results:
        rows_tf.extend(r)
        cols_tf.extend(c)
        data_tf.extend(tf)

        rows_tfidf.extend(r)
        cols_tfidf.extend(c)
        data_tfidf.extend(tfidf)

        rows_wfidf.extend(r)
        cols_wfidf.extend(c)
        data_wfidf.extend(wfidf)

    #Build sparse matrices (CSR format)
    tf_matrix = sparse.csr_matrix((data_tf, (rows_tf, cols_tf)), shape=(N, V))
    tfidf_matrix = sparse.csr_matrix((data_tfidf, (rows_tfidf, cols_tfidf)), shape=(N, V))
    wfidf_matrix = sparse.csr_matrix((data_wfidf, (rows_wfidf, cols_wfidf)), shape=(N, V))

    #Normalize all vectors (row-wise L2 normalization)
    tf_matrix = normalize(tf_matrix, norm='l2', axis=1)
    tfidf_matrix = normalize(tfidf_matrix, norm='l2', axis=1)
    wfidf_matrix = normalize(wfidf_matrix, norm='l2', axis=1)

    return allDocs, tf_matrix, tfidf_matrix, wfidf_matrix, idf, V


def computeTopKSimilarPairs(vectors: sparse.csr_matrix, docIDs: list[str], k: int = 5):
    #Compute cosine similarity matrix
    similarity_matrix = vectors @ vectors.T

    topPairs = []
    for i in range(similarity_matrix.shape[0]):
        row = similarity_matrix.getrow(i).toarray().ravel()
        top_k_idx = np.argpartition(-row, range(min(k + 1, len(row))))[:k + 1]
        for j in top_k_idx:
            if i < j and row[j] > 0:
                topPairs.append((docIDs[i], docIDs[j], float(row[j])))

    topPairs.sort(key=lambda x: x[2], reverse=True)
    return topPairs[:k] if k and k > 0 else topPairs
