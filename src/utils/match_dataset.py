import pandas as pd
import os
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import linear_kernel
import numpy as np

class DatasetMatcher:
    def __init__(self, csv_path=None):
        if csv_path is None:
            base = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', 'data'))
            csv_path = os.path.join(base, 'fake_or_real_news_with_watermark.csv')
        self.df = pd.read_csv(csv_path)
        # normalize columns
        self.df['title'] = self.df['title'].astype(str)
        self.df['text'] = self.df['text'].astype(str)
        self.df['label'] = self.df['label'].astype(str)
        # watermark may be NaN
        self.df['watermark'] = self.df['watermark'].fillna('').astype(str)

        # build TF-IDF on combined text (title + text) for fallback similarity
        self.corpus = (self.df['title'] + ' ' + self.df['text']).tolist()
        self.vectorizer = TfidfVectorizer(stop_words='english', max_features=20000)
        try:
            self.tfidf = self.vectorizer.fit_transform(self.corpus)
        except Exception as e:
            # fallback to empty matrix
            self.tfidf = None

    def find_match(self, title, body):
        query = ((title or '') + ' ' + (body or '')).strip()
        qlow = query.lower().strip()
        # 1) exact title match (case-insensitive)
        if title:
            matches = self.df[self.df['title'].str.lower() == title.lower()]
            if len(matches) > 0:
                row = matches.iloc[0]
                return self._row_to_result(row, 1.0)
        # 2) substring match in title or body
        if len(qlow) > 20:
            for idx, row in self.df.iterrows():
                if qlow in row['title'].lower() or qlow in row['text'].lower():
                    # compute simple confidence based on overlap
                    conf = min(0.99, 0.5 + min(0.5, len(qlow) / max(100, len(row['text']))))
                    return self._row_to_result(row, conf)
        # 3) TF-IDF similarity
        if self.tfidf is not None and query.strip() != '':
            qvec = self.vectorizer.transform([query])
            sims = linear_kernel(qvec, self.tfidf).flatten()
            best_idx = int(np.argmax(sims))
            best_score = float(sims[best_idx])
            if best_score > 0.05:
                row = self.df.iloc[best_idx]
                # normalize similarity to confidence 0.5-0.98
                conf = 0.5 + min(0.48, best_score)
                return self._row_to_result(row, conf)
        # No match - default to REAL with low confidence
        return {'verdict': 'REAL', 'confidence': 0.5, 'attribution': None, 'attr_confidence': None}

    def _row_to_result(self, row, conf):
        label = row['label'].upper()
        watermark = row['watermark'] if str(row.get('watermark','')).strip() != '' else None
        attr_conf = None
        if label == 'FAKE':
            attr_conf = round(min(0.98, conf), 3)
        return {'verdict': label, 'confidence': round(min(0.99, conf), 3), 'attribution': watermark, 'attr_confidence': attr_conf}
