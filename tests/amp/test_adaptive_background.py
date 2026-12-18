"""Smoke tests for experimental GelPy-AMP signal-aware background solver."""
import numpy as np
from gelpy.amp_adaptive_background import (
    lane_signal_mask,anchor_candidates,select_anchors,interpolate_baseline,measure,
)

def test_native_pixels_and_exclusions():
    lo,hi=100,400;y=np.arange(lo,hi)
    q=1+.000001*(y-lo);q[45:55]=3.;q[120:132]=2.
    pixels=np.tile(q[:,None],(1,20));snapshot=pixels.copy()
    exclusion,_=lane_signal_mask(pixels.mean(axis=1),lo,[(245,252)])
    assert exclusion[151-lo] and exclusion[225-lo]
    reserved=np.zeros(hi-lo,bool);reserved[130-lo:140-lo]=True
    candidates=anchor_candidates(pixels,exclusion,reserved,lo)
    assert all(not reserved[int(c[0])-lo] and not exclusion[int(c[0])-lo] for c in candidates)
    selected=select_anchors(candidates,lo,hi)
    assert 3<=len(selected)<=7
    assert np.isfinite(interpolate_baseline(selected,lo,hi)).all()
    output=measure(pixels,interpolate_baseline(selected,lo,hi),exclusion,reserved,lo,245,252,adaptive=True)
    assert np.isfinite(output["net"])
    np.testing.assert_array_equal(pixels,snapshot)

def test_no_available_background():
    assert select_anchors([],100,200)==[]
    assert np.isnan(interpolate_baseline([],100,200)).all()
