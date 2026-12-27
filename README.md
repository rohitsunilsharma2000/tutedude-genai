# Content-based Movie Recommendation System

Dataset: IMDB top 1000 movies (Kaggle):
https://www.kaggle.com/datasets/harshitshankhdhar/imdb-dataset-of-top-1000-movies-and-tv-shows

## Data source status
Public mirror of Kaggle IMDb Top 1000 CSV

**For submission, use the real Kaggle CSV, not the offline teaching demo.**

## Run locally
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Deployment on Render
Use Web Service (Python) and configure:
- Build command: `pip install -r requirements.txt`
- Start command: `streamlit run app.py --server.address 0.0.0.0 --server.port $PORT --server.headless true`

Include `app.py`, `requirements.txt`, `README.md` and `recommendation_movies.csv` in the GitHub repository.
