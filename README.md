Fake News Detection - Review Demo
---------------------------------

Quickstart:

1) Backend
$ cd fake-news-review
$ python3 -m venv venv
$ source venv/bin/activate
$ pip install -r requirements.txt
$ uvicorn src.api.main:app --reload

Open http://127.0.0.1:8000/docs to test the API.

2) Frontend
$ cd frontend
$ npm install
$ npm start

Open http://localhost:3000 to use the UI.

Notes:
- The backend reads the dataset at data/fake_or_real_news_with_watermark.csv and returns verdict and attribution that match dataset entries.
- Matching priority: exact title match -> substring match -> similarity via TF-IDF nearest neighbor.
