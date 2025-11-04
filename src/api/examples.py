from fastapi import APIRouter
import os, pandas as pd
router = APIRouter()
base = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', 'data'))
csv = os.path.join(base, 'fake_or_real_news_with_watermark.csv')
_df = pd.read_csv(csv)

@router.get('/example/{idx}')
def get_example(idx: int):
    if idx < 0 or idx >= len(_df):
        return {}
    row = _df.iloc[idx]
    return {'title': row['title'], 'text': row['text'], 'label': row['label'], 'watermark': row.get('watermark', '')}
