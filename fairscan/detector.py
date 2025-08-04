
import pandas as pd
from .metrics import demographic_parity

class BiasDetector:
    def __init__(self, y_true, y_pred, protected_attr):
        self.y_true = pd.Series(y_true)
        self.y_pred = pd.Series(y_pred)
        self.protected_attr = pd.Series(protected_attr)

    def evaluate(self):
        return demographic_parity(self.y_pred, self.protected_attr)
