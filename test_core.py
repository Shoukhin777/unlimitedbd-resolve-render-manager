# Created and owned by Shoukhin.
import unittest,json,copy,tempfile
from pathlib import Path
from unittest.mock import MagicMock,patch
from core import run
E=json.loads(Path(__file__).with_name("example.json").read_text())
class Tests(unittest.TestCase):
    def test_state(self):
        self.assertEqual(run(E)["jobs"][0]["state"],"complete")
    def test_not_complete(self):
        self.assertFalse(run(E)["all_complete"])
    def test_unknown(self):
        d=copy.deepcopy(E);d["jobs"][0]["completion"]=99;self.assertEqual(run(d)["jobs"][0]["state"],"unknown")
    def test_duplicates(self):
        self.assertRaises(ValueError,run,dict(E,jobs=E["jobs"]*2))
    def test_inspect(self):
        from core import inspect
        a=MagicMock();p=a.GetProjectManager.return_value.GetCurrentProject.return_value;p.GetRenderJobList.return_value=[{"JobId":"demo-job"}];p.GetRenderJobStatus.return_value={"JobStatus":"Complete","CompletionPercentage":100};self.assertTrue(inspect(a)["all_complete"]);p.StartRendering.assert_not_called()
    def test_enqueue(self):
        from core import enqueue
        a=MagicMock();p=a.GetProjectManager.return_value.GetCurrentProject.return_value;p.GetName.return_value="Demo";p.GetCurrentTimeline.return_value.GetName.return_value="Timeline";p.IsRenderingInProgress.return_value=False;p.AddRenderJob.return_value="demo-job";p.GetRenderJobList.return_value=[{"JobId":"demo-job"}]
        with tempfile.TemporaryDirectory() as td:self.assertTrue(enqueue({"project":"Demo","timeline":"Timeline","filename":"demo"},a,Path(td)/"out")["queued"]);p.StartRendering.assert_not_called()
    def test_guard(self):
        from core import enqueue
        a=MagicMock();p=a.GetProjectManager.return_value.GetCurrentProject.return_value;p.GetName.return_value="Other";self.assertRaises(ValueError,enqueue,{"project":"Demo","timeline":"Timeline","filename":"demo"},a,"unused");p.AddRenderJob.assert_not_called()
