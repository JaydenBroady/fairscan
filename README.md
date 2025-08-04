
#  FairScan

**FairScan** is a real-time AI bias detection SDK/API that helps machine learning practitioners and teams identify and mitigate algorithmic bias in decision-making models. Whether you're building models for hiring, lending, healthcare, or justice — FairScan gives you insights into fairness, transparency, and ethical impact.

---

## 🚀 Features

- ✅ Evaluate bias across protected attributes (e.g. gender, race)
- ✅ Supports fairness metrics like **Demographic Parity**
- ✅ Lightweight and modular SDK for Python
- ✅ Easy integration into ML pipelines
- ✅ Optional CLI and dashboard in future versions

---

## 📊 Fairness Metrics

- **Demographic Parity** – Checks if positive outcomes are evenly distributed across groups
- **Coming soon**: Equal Opportunity, Disparate Impact, Predictive Parity

---

## 📦 Installation

Clone the repo and install in editable mode:

```bash
git clone https://github.com/JaydenBroady/fairscan.git
cd fairscan
pip install -e .
```

---

## 🧪 Example Usage

```python
from fairscan.detector import BiasDetector

bias = BiasDetector(y_true, y_pred, protected_attr='gender')
report = bias.evaluate()
print(report)
```

---

## 📈 Visual Output

```python
import matplotlib.pyplot as plt

report = bias.evaluate()
plt.bar(report.keys(), report.values())
plt.title("Demographic Parity by Group")
plt.ylabel("Positive Prediction Rate")
plt.show()
```

---

## 💡 Roadmap

- [ ] Add more fairness metrics (Equal Opportunity, etc.)
- [ ] Bias mitigation strategies
- [ ] Streamlit dashboard
- [ ] PDF compliance reports
- [ ] PyPI distribution

---

## 🤝 Contributing

Pull requests are welcome. Open an issue first to discuss changes.

---

## 📄 License

MIT — free to use and modify.
