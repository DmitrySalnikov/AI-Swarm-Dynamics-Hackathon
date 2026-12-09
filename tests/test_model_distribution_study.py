"""Financial admission and model preflight checks without provider calls."""
import tempfile
import unittest
from pathlib import Path
from threading import Condition
from unittest.mock import patch

from scripts.run_model_distribution_study import SharedBudget, StudyClient
from swarm_pipeline.runner import Config


class ModelStudyTests(unittest.TestCase):
    def test_unreceipted_attempt_uses_full_reservation(self):
        with tempfile.TemporaryDirectory() as tmp:
            budget=SharedBudget(10,Path(tmp)/'budget.json')
            budget.reserve(6)
            budget.settle(6,6,{'unreceipted':True})
            self.assertEqual(budget.pending,0)
            with self.assertRaises(RuntimeError):
                budget.reserve(5)
            budget.reserve(4)
            self.assertEqual(budget.spent+budget.pending,10)

    def test_schema_rejection_blocks_later_calls_to_that_model(self):
        with tempfile.TemporaryDirectory() as tmp:
            budget=SharedBudget(10,Path(tmp)/'budget.json')
            gate={'state':'new','condition':Condition()}
            client=StudyClient('offline',budget,Config(condition='cooperative',agents=1),{},gate)
            response={'usage':None,'finish_reason':'transport_error','http_status':400}
            with patch('scripts.run_model_distribution_study.RetainingClient.complete',return_value=response) as api:
                self.assertEqual(client.complete({'reserved_rub':2,'call':0}),response)
                with self.assertRaises(RuntimeError):
                    client.complete({'reserved_rub':2,'call':1})
                self.assertEqual(api.call_count,1)
            self.assertEqual(budget.spent,2)
            self.assertEqual(budget.pending,0)


if __name__=='__main__':
    unittest.main()
