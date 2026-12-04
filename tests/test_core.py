import unittest
import tempfile
from pathlib import Path
from types import SimpleNamespace as NS
from ai_engine import Engine,parse_scores
from database import History
import json

class Tests(unittest.TestCase):
    def test_history(self):
        with tempfile.TemporaryDirectory() as d:
            h=History(Path(d)/'test.db'); h.save('task',{'optimised':'better'}); self.assertEqual(h.list()[0]['optimised'],'better'); h.clear(); self.assertEqual(h.list(),[])
    def test_scores(self):
        score=dict(relevance=8,clarity=9,completeness=7,correctness=8,rationale='ok')
        self.assertEqual(parse_scores(json.dumps({'A':score,'B':score}))['A']['clarity'],9)
        score['clarity']=11
        with self.assertRaises(ValueError): parse_scores(json.dumps({'A':score,'B':score}))
    def test_engine_mock(self):
        class Fake:
            def create(self,**kwargs): return NS(choices=[NS(message=NS(content='answer'))],usage=NS(total_tokens=12))
        e=Engine('',client=NS(chat=NS(completions=Fake())))
        self.assertEqual(e.optimise('task','Zero-shot').text,'answer'); self.assertEqual(e.run('task').tokens,12)
if __name__=='__main__': unittest.main()
