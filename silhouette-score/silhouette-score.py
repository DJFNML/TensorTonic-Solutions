import numpy as np

def silhouette_score(X: list, labels: list[int]) -> float:
    """
    Returns the mean Silhouette Score as a Python float.
    """
    # Write code here
    cluster_dict = {}
    for i in range(len(labels)):
        if labels[i] in cluster_dict:
            cluster_dict[labels[i]].append(X[i])
        else:
            cluster_dict[labels[i]] = [X[i]]
    s = 0
    for cluster in cluster_dict:
        for x in cluster_dict[cluster]:
            a = 0
            for y in cluster_dict[cluster]:
                a += np.linalg.norm(x-y)
            a = a / (len(cluster_dict[cluster])-1)
            b = np.inf
            for cluster2 in cluster_dict:
                spec_b = 0
                for y in cluster_dict[cluster2]:
                    spec_b += np.linalg.norm(x-y)
                spec_b = spec_b / (len(cluster_dict[cluster2]))
                if spec_b < b and cluster2 != cluster:
                    b = spec_b
            s += (b-a) / max(a,b)

    return s/(len(X))

    