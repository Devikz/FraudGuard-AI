# IEEE-CIS Fraud Detection Dataset

FraudGuard AI uses the IEEE-CIS Fraud Detection dataset as the primary real-world dataset for machine learning model training and fraud scoring.

The raw CSV files are not included in this repository. Download them directly from Kaggle after accepting the competition rules:

```text
https://www.kaggle.com/c/ieee-fraud-detection/data
```

Expected local files:

```text
ml/data/ieee-cis/train_transaction.csv
ml/data/ieee-cis/train_identity.csv
ml/data/ieee-cis/test_transaction.csv
ml/data/ieee-cis/test_identity.csv
```

Do not commit these CSV files. They are ignored by `.gitignore` through:

```text
ml/data/ieee-cis/*.csv
```

`sample_submission.csv` is not used by FraudGuard AI.
