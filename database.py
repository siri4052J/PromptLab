import sqlite3
import json
from pathlib import Path

class History:
    def __init__(self, path=None):
        self.path = Path(path or Path(__file__).parent/'data'/'history.sqlite3')
        self.path.parent.mkdir(parents=True,exist_ok=True)
        with sqlite3.connect(self.path) as db:
            db.execute('CREATE TABLE IF NOT EXISTS runs (id INTEGER PRIMARY KEY, created TEXT DEFAULT CURRENT_TIMESTAMP, task TEXT NOT NULL, payload TEXT NOT NULL)')
    def save(self, task, payload):
        with sqlite3.connect(self.path) as db:
            db.execute('INSERT INTO runs(task,payload) VALUES (?,?)',(task,json.dumps(payload)))
    def list(self):
        with sqlite3.connect(self.path) as db:
            return [{'id':i,'created':c,'task':t,**json.loads(p)} for i,c,t,p in db.execute('SELECT id,created,task,payload FROM runs ORDER BY id DESC')]
    def clear(self):
        with sqlite3.connect(self.path) as db:
            db.execute('DELETE FROM runs')
