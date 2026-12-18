=======
GitHub README content

> > > > > > > origin/main# Mall Customer Segmentation

A machine learning project that groups mall customers into five segments using **K-Means clustering**. The Streamlit application accepts a customer's gender, age, annual income, and spending score, then predicts the cluster to which the customer belongs.

## Project overview

Customer segmentation helps businesses understand groups of shoppers with similar characteristics. This project uses the Mall Customers dataset and an unsupervised learning workflow to explore customer groups.

- **Algorithm:** K-Means (`n_clusters=5`)
- **Input features:** Gender, Age, Annual Income (k$), Spending Score (1-100)
- **Dataset:** `Mall_Customers.csv` (200 customer records)
- **Interactive app:** Streamlit
- **Saved model:** `models/kmeans_model.pkl`

## Project structure

```text
kmeans/
├── customer.py
├── kmeans.ipynb
├── Mall_Customers.csv
├── models/
│   └── kmeans_model.pkl
├── requirements.txt
├── .gitignore
└── README.md
```

## Run locally

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
cd YOUR-REPOSITORY
```

### 2. Create and activate a virtual environment (recommended)

Windows:

```bash
python -m venv .venv
.venv\Scripts\activate
```

macOS / Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Start the Streamlit app

```bash
streamlit run customer.py
```

Streamlit will print a local URL, usually `http://localhost:8501`.

## Deploy on Streamlit Community Cloud

1. Push this project to a GitHub repository.
2. Open [Streamlit Community Cloud](https://share.streamlit.io/).
3. Sign in with GitHub and choose **Create app**.
4. Select the repository and branch.
5. Set the **Main file path** to `customer.py`.
6. Deploy the app.

Keep `models/kmeans_model.pkl` in the GitHub repository because the app loads this saved model at runtime.

## How it works

1. The notebook loads and explores the Mall Customers dataset.
2. `CustomerID` is excluded from the clustering features.
3. Numerical columns are imputed with the median and standardized.
4. The categorical `Genre` column is imputed with its most frequent value and one-hot encoded.
5. K-Means is configured to create five clusters.
6. The Streamlit form collects a new customer's details and displays the predicted cluster.

## Important implementation note

The supplied notebook saves a dictionary of clustering estimators in `models/kmeans_model.pkl`, rather than saving a complete preprocessing-and-model pipeline. The supplied Streamlit script therefore prepares the five model input features manually using the dataset's scaling values and the `Female`, `Male` one-hot feature order. Keep that feature order and preprocessing consistent with the notebook if you change or retrain the model.

The model is serialized with Joblib/pickle. For reliable deployment, use a scikit-learn version compatible with the version used when the model was trained. If loading fails after deployment, check the training environment's scikit-learn version and pin that version in `requirements.txt`.

## Notes

- Cluster numbers are labels, not rankings. For example, Cluster 4 is not inherently better than Cluster 1.
- # K-Means is an unsupervised algorithm. The cluster output represents similarity in the feature space, not a verified customer category.

# mall-customer-segmentation

Mall Customer Segmentation using K-Means Clustering and Machine Learning. An interactive Streamlit application that predicts customer segments based on gender, age, annual income, and spending score, helping businesses understand customer behaviour and purchasing patterns.

> > > > > > > 362fbdb44f3fb0ccfa3960a411fbd736a459e1e8
