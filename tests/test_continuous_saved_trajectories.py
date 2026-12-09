"""Ensure continuous streams depend on own output, not phase labels or inboxes."""
import json
from pathlib import Path
import tempfile
import unittest
from scripts.build_continuous_saved_trajectories import own_streams


class ContinuousStreamTests(unittest.TestCase):
    def test_phase_labels_and_received_text_do_not_enter_stream(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            (root/'state.json').write_text(json.dumps({'status':'completed','pending':None,'agents':{'1':{}}}))
            for call,phase in ((0,'negotiation'),(1,'solving'),(2,'exchange')):
                p=root/'calls'/f'{call:06d}';p.mkdir(parents=True)
                (p/'request.json').write_text(json.dumps({'call':call,'agent':1,
                    'context':{'phase':phase,'inbox':['RECEIVED_SECRET']}}))
                (p/'response.json').write_text(json.dumps({'reasoning':f'thought {call}','content':f'output {call}'}))
            reasoning,_=own_streams(root,'reasoning')
            full,_=own_streams(root,'all_output')
            self.assertEqual(reasoning[1],'thought 0\n\nthought 1\n\nthought 2')
            self.assertEqual(full[1],'thought 0\n\noutput 0\n\nthought 1\n\noutput 1\n\nthought 2\n\noutput 2')
            for p in root.glob('calls/*/request.json'):
                q=json.loads(p.read_text());q['context']['phase']='UNKNOWN';p.write_text(json.dumps(q))
            self.assertEqual(own_streams(root,'all_output')[0],full)
            self.assertNotIn('RECEIVED_SECRET',full[1])


if __name__=='__main__':unittest.main()
