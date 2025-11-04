from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional

from src.utils.match_dataset import DatasetMatcher
from src.preprocessing.clean_text import clean_text
from src.api import examples

# ✅ Create the app once
app = FastAPI(title='Fake News Detection - Review Demo')

# ✅ Enable CORS (frontend connection)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ✅ Include example routes
app.include_router(examples.router)

# ✅ Initialize dataset matcher
matcher = DatasetMatcher()


# ---------- Routes ----------
class Article(BaseModel):
    title: Optional[str] = None
    body: Optional[str] = None


@app.get('/')
def read_root():
    return {'status': 'ok', 'message': 'Fake News Detection - Review Demo'}


@app.post('/analyze')
def analyze(article: Article):
    text = ''
    if article.title:
        text += article.title + '\n'
    if article.body:
        text += article.body
    text = clean_text(text)
    res = matcher.find_match(article.title, article.body)
    return res
