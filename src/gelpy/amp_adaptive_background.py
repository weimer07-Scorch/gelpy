"""GelPy-AMP experimental signal-aware adaptive background module.

Opt-in research module; does NOT replace the validated GelPy background registry.
Band integration remains on untouched native pixels. All filters act on the
signal-exclusion mask only. Full cross-blot driver and tests are in the
GelPy_AMP_v020_adaptive_anchor_full.zip research export.
"""
from dataclasses import dataclass
import numpy as np
from scipy.ndimage import gaussian_filter1d, percentile_filter, binary_dilation

@dataclass(frozen=True)
class AnchorConfig:
    n_min: int = 3
    n_max: int = 7
    window_rows: int = 7
    band_margin: int = 5
    tail_dilate: int = 3
    noise_floor: float = 0.00038
    mask_noise_factor: float = 3.0
    anchor_gap: int = 14
    target_search: int = 65
    required_coverage: float = .70

def lane_signal_mask(q, lo, roi_ranges, cfg=AnchorConfig()):
    q = np.asarray(q, dtype=float)
    bg = gaussian_filter1d(percentile_filter(q, percentile=20, size=81, mode="nearest"), 8)
    residual = q-bg
    quiet = residual[residual < np.quantile(residual, .65)]
    noise = max(1.4826*np.median(np.abs(quiet-np.median(quiet))), 1e-5)
    threshold = max(cfg.mask_noise_factor*noise, cfg.noise_floor)
    peaks = residual > threshold
    peaks[1:-1] |= peaks[:-2] & peaks[2:]
    excluded = binary_dilation(peaks, iterations=cfg.tail_dilate)
    yy = lo+np.arange(len(q))
    for y0,y1 in roi_ranges:
        excluded |= (yy>=y0-cfg.band_margin)&(yy<y1+cfg.band_margin)
    return excluded, dict(noise=noise, threshold=threshold)

def anchor_candidates(pixels, excluded, reserved, lo, cfg=AnchorConfig()):
    q = pixels.mean(axis=1); half = cfg.window_rows//2; out=[]
    for i in range(half+1, len(q)-half-1):
        if np.any(excluded[i-half:i+half+1]) or np.any(reserved[i-half:i+half+1]):
            continue
        block=pixels[i-half:i+half+1]; med=float(np.median(block))
        out.append((i+lo,med,float(np.median(np.abs(block-med))),
                    float(np.median(np.abs(np.diff(q[i-half:i+half+1]))))))
    return out

def select_anchors(candidates, lo, hi, cfg=AnchorConfig(), fixed_n=None):
    if not candidates: return []
    arr=np.asarray(candidates,dtype=float)
    counts=[fixed_n] if fixed_n is not None else [5,6,7]
    chosen=[]
    for n in counts:
        trial=[]
        for target in np.linspace(lo+18,hi-19,n):
            avail=arr[np.abs(arr[:,0]-target)<=cfg.target_search]
            if trial and len(avail):
                avail=avail[np.array([min(abs(z[0]-t[0]) for t in trial)>=cfg.anchor_gap
                                      for z in avail], dtype=bool)]
            if len(avail)==0: continue
            score=np.abs(avail[:,0]-target)+np.minimum(avail[:,2]*500,.9)+np.minimum(avail[:,3]*500,.9)
            trial.append(avail[np.argmin(score)].tolist())
        if len(trial)>len(chosen): chosen=trial
        if fixed_n is None and len(chosen)>=5:
            coverage=(max(x[0] for x in chosen)-min(x[0] for x in chosen))/(hi-lo)
            if coverage>=cfg.required_coverage: break
    if fixed_n is None and len(chosen)>=cfg.n_min:
        while len(chosen)<cfg.n_max:
            sorted_c=sorted(chosen,key=lambda x:x[0])
            gaps=[(sorted_c[i+1][0]-sorted_c[i][0],(sorted_c[i+1][0]+sorted_c[i][0])/2)
                  for i in range(len(sorted_c)-1)]
            gaps=[g for g in gaps if g[0]>105]
            if not gaps: break
            gap,mid=max(gaps,key=lambda z:z[0])
            avail=arr[np.abs(arr[:,0]-mid)<=min(40,gap/3)]
            if len(avail):
                avail=avail[np.array([min(abs(z[0]-x[0]) for x in chosen)>=cfg.anchor_gap
                                      for z in avail],dtype=bool)]
            if len(avail)==0: break
            score=np.abs(avail[:,0]-mid)+np.minimum(avail[:,2]*500,1)+np.minimum(avail[:,3]*500,1)
            chosen.append(avail[np.argmin(score)].tolist())
    if fixed_n is None and len(chosen)<cfg.n_min:
        for target in np.linspace(lo+18,hi-19,cfg.n_min):
            avail=arr
            if chosen:
                avail=avail[np.array([min(abs(z[0]-x[0]) for x in chosen)>=cfg.anchor_gap
                                      for z in avail],dtype=bool)]
            if not len(avail):break
            chosen.append(avail[np.argmin(np.abs(avail[:,0]-target))].tolist())
            if len(chosen)>=cfg.n_min:break
    return sorted(chosen,key=lambda z:z[0])[:cfg.n_max]

def interpolate_baseline(anchors, lo, hi):
    if not anchors:return np.full(hi-lo,np.nan)
    return np.interp(np.arange(lo,hi),[x[0] for x in anchors],[x[1] for x in anchors])

def measure(pixels, baseline, excluded, reserved, lo, y0, y1, adaptive=False):
    rows=np.arange(y0,y1)-lo
    area=pixels.shape[1]*len(rows)
    signal=float((pixels[rows]-baseline[rows,None]).sum())
    def flank(side):
        if side=="upper": yy=np.arange(max(lo,y0-40),y0-3)[::-1]
        else: yy=np.arange(y1+3,min(lo+len(excluded),y1+40))
        yy=yy[(yy>=lo)&(yy<lo+len(excluded))]
        yy=yy[~(excluded[yy-lo]|reserved[yy-lo])]
        if len(yy)<5:return None,yy
        sel=yy[:5]
        return float(np.median(pixels.mean(axis=1)[sel-lo]-baseline[sel-lo])),sel
    upper,up_rows=flank("upper");lower,low_rows=flank("lower")
    mode="baseline-only";weight=0.;delta=0.
    if adaptive:
        if upper is not None and lower is not None:
            mode="two-sided";weight=.5;delta=(upper+lower)/2
        elif upper is not None or lower is not None:
            mode="one-sided";weight=.25;delta=upper if upper is not None else lower
    return dict(net=signal-area*weight*delta,anchor_net=signal,mode=mode,
                n_upper=len(up_rows),n_lower=len(low_rows),weight=weight,
                upper_rows=";".join(map(str,up_rows[:5])),
                lower_rows=";".join(map(str,low_rows[:5])),
                raw_mean=float(pixels[rows].mean()),
                baseline_mean=float(baseline[rows].mean()))
