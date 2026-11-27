import numpy as np

def classification_metrics(y_true: list[int], y_pred: list[int], average: str = "micro", pos_label: int = 1) -> dict:
    """
    Returns a dictionary containing accuracy, precision, recall, and f1 rounded to six decimals.
    """
    # Write code here
    acc_p = 0
    for i in range(len(y_pred)):
        if y_pred[i] == y_true[i]:
            acc_p += 1

    accuracy = acc_p / len(y_pred)
    class_dict = {}
    for x in np.concatenate([y_true, y_pred]):
        if x not in class_dict:
            class_dict[x] =[0,0,0,0]

    for x in y_true:
        class_dict[x][3] += 1 

    for i in range(len(y_true)):
        if y_true[i] == y_pred[i]:
            class_dict[y_true[i]][0] += 1 #true positive
        else:
            class_dict[y_true[i]][1] += 1 #false negative
            class_dict[y_pred[i]][2] += 1 #false positive
            
    if average == "micro":
        tp = 0
        fp = 0
        fn = 0
        for cla in class_dict:
            tp += class_dict[cla][0]
            fp += class_dict[cla][2]
            fn += class_dict[cla][1]

        return {"accuracy": accuracy, "precision": tp / (tp + fp), "recall": tp / (tp + fn), "f1": (2 * tp) / (2*tp + fp + fn)}

    avg_dict = {}
    for cla in class_dict:
        p = class_dict[cla][0] / (class_dict[cla][0] + class_dict[cla][2])
        r = class_dict[cla][0] / (class_dict[cla][0] + class_dict[cla][1])
        if p+r == 0:
            f = 0
        else:
            f = (2 * p * r) / (p + r)
        a = (class_dict[cla][3] - class_dict[cla][1] - class_dict[cla][2]) / class_dict[cla][3]
        avg_dict[cla] = [p,r,f,a]
    if average == "binary":
        return {"accuracy": accuracy, "precision": avg_dict[pos_label][0], "recall": avg_dict[pos_label][1], "f1": avg_dict[pos_label][2]}
    if average == "macro":
        tp = 0
        tr = 0
        tf = 0
        ta = 0
        for cla in avg_dict:
            tp += avg_dict[cla][0]
            tr += avg_dict[cla][1]
            tf += avg_dict[cla][2]
            ta += avg_dict[cla][3]
        return {"accuracy": accuracy, "precision": tp / len(avg_dict), "recall": tr / len(avg_dict), "f1": tf / len(avg_dict)}
    if average == "weighted":
        tp = 0
        tr = 0
        tf = 0
        ta = 0
        for cla in avg_dict:
            tp += avg_dict[cla][0] * (class_dict[cla][3] / len(y_true))
            tr += avg_dict[cla][1] * (class_dict[cla][3] / len(y_true))
            tf += avg_dict[cla][2] * (class_dict[cla][3] / len(y_true))
            ta += avg_dict[cla][3] * (class_dict[cla][3] / len(y_true)) 
            
        return {"accuracy": accuracy, "precision": tp, "recall": tr, "f1": tf}