"""Experimental GelPy-AMP background anchor quality diagnostics.

Reason codes distinguish direct signal evidence from conservative warnings.
These scores are QC heuristics, not protein contamination probabilities.
No automatic replacement of baseline anchor or quantified ROI is performed.
"""
from dataclasses import dataclass
import numpy as np

@dataclass(frozen=True)
class AnchorQCConfig:
    window_rows: int = 7
    band_margin_rows: int = 5
    noise_floor: float = 0.00038
    minimal_anchors: int = 3
    minimal_span_fraction: float = 0.70

def classify_anchor(y, intensity_rows, signal_threshold_rows, roi_intervals,
                    expanded_mask_rows=None, threshold=0.00038, config=AnchorQCConfig()):
    vals=np.asarray(intensity_rows,dtype=float)
    raw=np.asarray(signal_threshold_rows,dtype=bool)
    expanded=raw if expanded_mask_rows is None else np.asarray(expanded_mask_rows,dtype=bool)
    if len(vals)!=config.window_rows or raw.shape!=vals.shape or expanded.shape!=vals.shape:
        raise ValueError("Expected matching seven-row window arrays")
    if not np.isfinite(vals).all() or not np.isfinite(threshold) or threshold<=0:
        raise ValueError("Nonfinite values or invalid threshold")
    rows=np.arange(y-config.window_rows//2,y+config.window_rows//2+1)
    core=any(np.any((rows>=s)&(rows<t)) for s,t in roi_intervals)
    margin=any(np.any((rows>=s-config.band_margin_rows)&(rows<t+config.band_margin_rows))
               for s,t in roi_intervals)
    direct=bool(raw.any()); any_mask=bool(expanded.any())
    reason=("ROI_OVERLAP" if core else "DIRECT_SIGNAL" if direct else
            "BAND_MARGIN" if margin else "SIGNAL_DILATION" if any_mask else "CLEAN")
    med=float(np.median(vals));mad=float(np.median(abs(vals-med)))
    grad=float(np.median(abs(np.diff(vals))))
    score=min(100,25*direct+30*core+10*margin+8*any_mask+17*min(1,mad/threshold)+10*min(1,grad/threshold))
    return dict(reason=reason,hard_reject=bool(core or direct),
                soft_warning=bool((margin or any_mask) and not(core or direct)),
                score=round(score,2),direct_signal_rows=int(raw.sum()),
                mask_rows=int(expanded.sum()),median=med,mad=mad,gradient=grad)

def lane_qc(anchor_ys, anchor_reports, analysis_start, analysis_stop, config=AnchorQCConfig()):
    ys=np.asarray(anchor_ys,dtype=float)
    if len(ys)!=len(anchor_reports): raise ValueError("Anchor/report count mismatch")
    if analysis_stop<=analysis_start: raise ValueError("Invalid analysis range")
    span=(ys.max()-ys.min())/(analysis_stop-analysis_start) if len(ys)>=2 else 0.
    hard=sum(bool(r["hard_reject"]) for r in anchor_reports)
    soft=sum(bool(r["soft_warning"]) for r in anchor_reports)
    status=("FAIL_INSUFFICIENT_ANCHORS" if len(ys)<config.minimal_anchors or
            span<config.minimal_span_fraction else
            "REVIEW_SIGNAL_CONTAMINATION" if hard else
            "REVIEW_PROXIMITY" if soft else "PASS")
    return dict(status=status,n_anchors=len(ys),coverage_fraction=float(span),
                hard_flags=hard,soft_flags=soft,
                baseline_action="PRESERVE" if status=="PASS" else "PRESERVE_AND_FLAG")
