
import pandas as pd

def demographic_parity(y_pred, protected_attr):
    """
    Demographic parity: checks if positive outcomes are equally likely across groups.
    """
    df = pd.DataFrame({ "y_pred": y_pred, "group": protected_attr })
    positive_rate = df[df["y_pred"] == 1].groupby("group").size() / df.groupby("group").size()
    return positive_rate.to_dict()
