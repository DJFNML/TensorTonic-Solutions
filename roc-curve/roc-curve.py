import numpy as np

def roc_curve(y_true: list, y_score: list) -> dict:
    """
    Returns a dictionary with fpr, tpr, and thresholds.
    """
    # Write code here
    y_score = np.array(y_score)
    y_true = np.array(y_true)

    sorted_indices = y_score.argsort() 
    y_score = y_score[sorted_indices[::-1]]
    y_true = y_true[sorted_indices[::-1]]

    fpr = [0.0]
    tpr = [0.0]
    thresholds = [np.inf]

    for i, y in enumerate(y_score):
        #if y not in thresholds:
         #   thresholds.append(y)
        #else:
         #   tpr.pop()
          #  fpr.pop()
        if i < len(y_score) - 1:
            if y_score[i+1] == y:
                continue
        thresholds.append(y)
        pred_pos = y_true[:i+1]
        pred_neg = y_true[i+1:]
        tp = np.count_nonzero(pred_pos)
        fp = len(pred_pos) - tp
        p = np.count_nonzero(y_true)
        n = len(y_true) - p
        tpr.append(tp / p)
        fpr.append(fp / n)
        
            

    return {"fpr": fpr, "tpr": tpr, "thresholds": thresholds}
    