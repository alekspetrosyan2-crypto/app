"""Versioned, filtered, read-only local curriculum. Never executes user code."""
import hashlib,json
from pathlib import Path
from functools import lru_cache
ROOT=Path(__file__).resolve().parent
TOPICS=json.loads((ROOT/'topics.json').read_text())
LANGS={'en','hy','pt','es','fr','ru','de','cs','zh'}
LEVELS={'easy','medium','hard'}
def qid(topic,level,lang,q):
    return hashlib.sha256(json.dumps([topic,level,lang,q],ensure_ascii=False,separators=(',',':')).encode()).hexdigest()
def valid(topic,lang):
    if topic not in TOPICS or lang not in LANGS:raise ValueError('Invalid subject or language')
@lru_cache(maxsize=24)
def get_bank(topic,lang):
    valid(topic,lang)
    return json.loads((ROOT/'data/banks'/f'{TOPICS.index(topic)}-{lang}.json').read_text(encoding='utf8'))
@lru_cache(maxsize=12)
def get_practice(topic):
    if topic not in TOPICS:raise ValueError('Invalid subject')
    return json.loads((ROOT/'data/banks'/f'{TOPICS.index(topic)}-practice.json').read_text(encoding='utf8'))
