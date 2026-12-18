"""Test explainable background-anchor quality classification."""
import unittest
import numpy as np
from gelpy.amp_anchor_qc import classify_anchor, lane_qc

class TestAnchorQC(unittest.TestCase):
    def test_clean(self):
        x=classify_anchor(100,np.ones(7)*.004,[False]*7,[],[False]*7)
        self.assertEqual(x["reason"],"CLEAN")
        self.assertFalse(x["hard_reject"])
    def test_dilation_only_is_warning(self):
        x=classify_anchor(100,np.ones(7)*.004,[False]*7,[],[True]+[False]*6)
        self.assertEqual(x["reason"],"SIGNAL_DILATION")
        self.assertFalse(x["hard_reject"])
    def test_band_margin_warning(self):
        x=classify_anchor(100,np.ones(7)*.004,[False]*7,[(108,112)])
        self.assertEqual(x["reason"],"BAND_MARGIN")
    def test_roi_intersection_hard(self):
        x=classify_anchor(100,np.ones(7)*.004,[False]*7,[(102,108)])
        self.assertEqual(x["reason"],"ROI_OVERLAP")
        self.assertTrue(x["hard_reject"])
    def test_direct_signal_hard(self):
        x=classify_anchor(100,np.ones(7)*.004,[False,False,True,False,False,False,False],[])
        self.assertTrue(x["hard_reject"])
    def test_no_auto_replace(self):
        report=[dict(hard_reject=(i==2),soft_warning=False) for i in range(5)]
        d=lane_qc([200,310,440,570,680],report,185,740)
        self.assertEqual(d["status"],"REVIEW_SIGNAL_CONTAMINATION")
        self.assertEqual(d["baseline_action"],"PRESERVE_AND_FLAG")
    def test_sparse_anchors(self):
        d=lane_qc([200,220,240],[dict(hard_reject=False,soft_warning=False)]*3,185,740)
        self.assertEqual(d["status"],"FAIL_INSUFFICIENT_ANCHORS")
    def test_nan_rejected(self):
        with self.assertRaises(ValueError):
            classify_anchor(100,[1,float('nan'),1,1,1,1,1],[False]*7,[])
if __name__=="__main__":
    unittest.main()
