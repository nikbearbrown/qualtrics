"""Reproduce Squidward's Brewery's synthetic ordinal factor-analysis lesson."""
# %% Definitions and simulation
import csv, json, tempfile
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.optimize import linear_sum_assignment, minimize_scalar
from scipy.special import ndtr, ndtri
import matplotlib.pyplot as plt

SEED, N, TRAIN_N, PERMUTATIONS = 4172027, 600, 360, 100
ITEMS = {
    "welcome_1": "The staff made me feel welcome.",
    "welcome_2": "It was easy to get help from the staff.",
    "welcome_3": "Staff explained unfamiliar options clearly.",
    "welcome_4": "Staff responded promptly when I needed something.",
    "comfort_1": "The seating was comfortable.",
    "comfort_2": "It was easy to hold a conversation at my table.",
    "comfort_3": "The room temperature was comfortable.",
    "comfort_4": "I found the layout easy to navigate.",
    "choice_1": "There were enough options to choose from.",
    "choice_2": "I could find something that suited my tastes.",
    "choice_3": "The menu made the options easy to compare.",
    "choice_4": "The selection had a good balance of familiar and new choices.",
}
DOMAINS = ["Welcome", "Comfort", "Choice"]
LEVELS = ["Strongly disagree", "Disagree", "Neither agree nor disagree", "Agree", "Strongly agree"]

def simulate():
    rng = np.random.default_rng(SEED)
    phi = np.array([[1,.33,.23],[.33,1,.28],[.23,.28,1]])
    factor = rng.multivariate_normal(np.zeros(3), phi, size=N)
    # Uneven strengths and response thresholds, with tiny cross-domain effects.
    loading = np.repeat(np.eye(3),4,axis=0)
    loading *= np.array([.80,.78,.72,.74,.81,.76,.73,.75,.80,.79,.74,.76])[:,None]
    loading += .025*np.roll(np.repeat(np.eye(3),4,axis=0),1,axis=1)
    residual_sd = np.sqrt(1-np.diag(loading@phi@loading.T))
    propensity = factor@loading.T + rng.normal(size=(N,len(ITEMS)))*residual_sd
    cuts = np.array([-1.16,-.46,.16,.87])[None,:] + np.linspace(-.2,.2,len(ITEMS))[:,None]
    return 1+(propensity[:,:,None]>cuts[None,:,:]).sum(axis=2)

def validate_ordinal(x):
    if x.ndim != 2 or x.shape[1] != len(ITEMS) or not np.all(np.isin(x,np.arange(1,6))):
        raise ValueError("Expected 12 complete 1–5 ordinal fields.")
    if any(len(np.unique(col)) != 5 for col in x.T):
        raise ValueError("Every item must have all five categories in this example.")

# %% Two-step polychorics and common-factor extraction
QUAD_X, QUAD_W = leggauss(24)

def pair_rho(a,b,ta,tb):
    table = np.bincount((a-1)*5+(b-1),minlength=25).reshape(5,5)
    a2b2, ab = ta[:,None]**2+tb[None,:]**2, ta[:,None]*tb[None,:]
    fa, fb = ndtr(ta), ndtr(tb)
    baseline = fa[:,None]*fb[None,:]
    cdf = np.zeros((6,6))
    cdf[1:-1,-1], cdf[-1,1:-1], cdf[-1,-1] = fa, fb, 1
    def loss(rho):
        # Plackett identity: Phi_2(a,b;rho) = Phi(a)*Phi(b) plus the
        # integral of the bivariate density over correlation 0..rho.
        z = rho*(QUAD_X+1)/2
        den = 1-z*z
        density = np.exp(-(a2b2[:,:,None]-2*ab[:,:,None]*z)/(2*den))/(2*np.pi*np.sqrt(den))
        cdf[1:-1,1:-1] = baseline + rho/2*(density @ QUAD_W)
        probs = np.diff(np.diff(cdf,axis=0),axis=1)
        return -np.sum(table*np.log(np.maximum(probs,1e-14)))
    res=minimize_scalar(loss, method="bounded",bounds=(-.98,.98),options={"xatol":1e-5})
    if not res.success:
        raise RuntimeError("Polychoric optimization failed.")
    return res.x

def polychoric(x):
    validate_ordinal(x)
    thresholds = [ndtri(np.cumsum(np.bincount(c,minlength=6)[1:])[:-1]/len(c)) for c in x.T]
    r = np.eye(x.shape[1])
    for i in range(x.shape[1]):
        for j in range(i):
            r[i,j]=r[j,i]=pair_rho(x[:,i],x[:,j],thresholds[i],thresholds[j])
    v,u=np.linalg.eigh(r)
    repaired=bool(v.min()<1e-6)
    if repaired:
        m=(u*np.maximum(v,1e-6))@u.T
        scale=np.sqrt(np.diag(m))
        r=m/scale[:,None]/scale[None,:]
    return r, float(v.min()), repaired

def smc(r):
    return np.clip(1-1/np.diag(np.linalg.inv(r)),0,.999)

def common_spectrum(r):
    reduced=r.copy()
    np.fill_diagonal(reduced,smc(r))
    return np.linalg.eigvalsh(reduced)[::-1]

def parallel(x,r):
    rng=np.random.default_rng(SEED+51)
    null=[]
    repaired=0
    for _ in range(PERMUTATIONS):
        perm=np.column_stack([rng.permutation(j) for j in x.T])
        rp, _, repair=polychoric(perm)
        repaired += repair
        null.append(common_spectrum(rp))
    obs=common_spectrum(r)
    limit=np.quantile(null,.95,axis=0)
    # Only contiguous leading eigenvalues count; do not cherry-pick later crossings.
    return obs, limit, int(np.cumprod(obs>limit).sum()), repaired

def varimax(l):
    # Kaiser normalization, followed by orthogonal Varimax as Promax's first step.
    h=np.maximum(np.linalg.norm(l,axis=1),1e-10)
    x=l/h[:,None]
    rot=np.eye(l.shape[1])
    score=0.
    for _ in range(300):
        y=x@rot
        u,s,v=np.linalg.svd(x.T@(y**3-y@np.diag(np.diag(y.T@y))/x.shape[0]))
        rot=u@v
        nxt=s.sum()
        if abs(nxt-score)<1e-8:
            break
        score=nxt
    return (x@rot)*h[:,None]

def paf(r,k):
    h=smc(r)
    for i in range(500):
        reduced=r.copy()
        np.fill_diagonal(reduced,h)
        v,u=np.linalg.eigh(reduced)
        if v[-k] <= 0:
            raise ValueError("Requested more factors than positive common-factor roots.")
        l=u[:,-k:][:,::-1]*np.sqrt(v[-k:][::-1])
        nxt=(l*l).sum(axis=1)
        if np.max(np.abs(nxt-h))<1e-7:
            break
        h=nxt
    else:
        raise RuntimeError("Principal-axis factoring did not converge.")
    if (nxt>=1).any():
        raise ValueError("Heywood case: estimated communality ≥ 1.")
    orth=varimax(l)
    target=np.sign(orth)*np.abs(orth)**4
    transform=np.linalg.lstsq(orth,target,rcond=None)[0]
    covariance=np.linalg.inv(transform.T@transform)
    scale=np.sqrt(np.diag(covariance))
    transform=transform*scale[None,:]
    pattern=orth@transform
    phi=covariance/scale[:,None]/scale[None,:]
    approx=pattern@phi@pattern.T
    assert np.allclose(approx,l@l.T)
    rms=float(np.sqrt(np.mean((r-approx)[np.triu_indices(len(r),1)]**2)))
    return pattern,phi,nxt,rms,i+1

def position(l,phi,order,sign):
    return l[:,order]*sign,phi[np.ix_(order,order)]*np.outer(sign,sign)

def name_columns(l,phi):
    # Only label after EFA. Order/sign by the known simulated block means.
    means=np.vstack([l[i:i+4].mean(axis=0) for i in (0,4,8)])
    _, order=linear_sum_assignment(-np.abs(means))
    return position(l,phi,order,np.sign(means[np.arange(3),order]))

def match_holdout(l,h,phi):
    norms=np.linalg.norm(l,axis=0)[:,None]*np.linalg.norm(h,axis=0)[None,:]
    congr=(l.T@h)/norms
    _, order=linear_sum_assignment(-np.abs(congr))
    selected=congr[np.arange(l.shape[1]),order]
    h,phi=position(h,phi,order,np.sign(selected))
    return h,phi,np.abs(selected)

def kmo(r):
    inv=np.linalg.inv(r)
    p=-inv/np.sqrt(np.diag(inv)[:,None]*np.diag(inv)[None,:])
    ix=np.triu_indices(len(r),1)
    return float(np.sum(r[ix]**2)/(np.sum(r[ix]**2)+np.sum(p[ix]**2)))

# %% Fit, diagnostic comparisons and visualization
def analyze(x):
    train, test = x[:TRAIN_N], x[TRAIN_N:]
    r, eig, repair=polychoric(train)
    h, e_h, repair_h=polychoric(test)
    obs, null95, retained, null_repairs=parallel(train,r)
    if retained != 3:
        raise ValueError(f"This seeded fixture expects 3 retained factors, observed {retained}.")
    l, p, h2, rms, it=paf(r,retained)
    l,p=name_columns(l,p)
    lh, ph, h2_h, rhs, it_h=paf(h,retained)
    lh,ph,congr=match_holdout(l,lh,ph)
    expected=np.repeat(np.arange(3),4)
    assert (np.argmax(abs(l),axis=1)==expected).all()
    assert (congr>.90).all()
    return {"n": len(x), "train_n": len(train), "holdout_n":len(test), "seed":SEED, "permutations":PERMUTATIONS,
            "train_min_category_count":int(min(np.bincount(c,minlength=6)[1:].min() for c in train.T)),
            "holdout_min_category_count":int(min(np.bincount(c,minlength=6)[1:].min() for c in test.T)),
            "retained":retained,"spectrum":obs.tolist(),"null_95":null95.tolist(),
            "loadings":l.tolist(),"factor_correlations":p.tolist(),"communalities":h2.tolist(),
            "holdout_loadings":lh.tolist(),"holdout_factor_correlations":ph.tolist(),"holdout_communalities":h2_h.tolist(),
            "holdout_congruence":congr.tolist(),"kmo":[kmo(r),kmo(h)],"rms_residual":[rms,rhs],
            "paf_iterations":[it,it_h],"smallest_eigenvalue_raw":[eig,e_h],"covariance_repairs":[repair,repair_h],
            "null_repairs":null_repairs}

def write_csv(x, target):
    with target.open("w",encoding="utf-8",newline="") as f:
        w=csv.writer(f,lineterminator="\n")
        w.writerow(["synthetic_id","split",*ITEMS])
        w.writerows([f"SYNTH_EFA_{i+1:04}","exploration" if i<TRAIN_N else "holdout",*row] for i,row in enumerate(x))

def write_figures(m, dest, show=False):
    plt.rcParams.update({"svg.fonttype":"none","svg.hashsalt":"squidwards-ordinal-efa","font.size":10,
                         "axes.spines.top":False,"axes.spines.right":False,"text.color":"#172d4d",
                         "axes.labelcolor":"#172d4d","xtick.color":"#172d4d","ytick.color":"#172d4d"})
    x=np.arange(1,len(ITEMS)+1)
    fig,ax=plt.subplots(figsize=(8,4.2),layout="constrained")
    ax.plot(x,m["spectrum"],"o-",color="#17395c",linewidth=2,label="Observed ordinal common-factor roots")
    ax.plot(x,m["null_95"],"s--",color="#95620d",linewidth=1.7,label="95th percentile from shuffled items")
    ax.axvspan(.5,m["retained"]+.5,color="#bce1e2",alpha=.55,label="Retained")
    ax.axhline(0,color="#a0aebd",linewidth=.7)
    ax.set(xlabel="Factor position",ylabel="Eigenvalue",xticks=x,title="Three leading roots exceed the shuffled-item benchmark")
    ax.legend(loc="upper right",frameon=False)
    fig.savefig(dest/"squidwards-efa-scree.svg",metadata={"Date":None},bbox_inches="tight")
    if show: plt.show()
    plt.close(fig)
    fig,axes=plt.subplots(1,2,figsize=(8.5,5.4),sharey=True,layout="constrained")
    for ax,key,title in zip(axes,["loadings","holdout_loadings"],["Exploration (n=360)","Holdout (n=240)"]):
        l=np.asarray(m[key]); im=ax.imshow(l,cmap="RdBu",vmin=-1,vmax=1,aspect="auto")
        ax.set_xticks(range(3),DOMAINS)
        ax.set_yticks(range(12),list(ITEMS))
        ax.set_title(title,pad=11)
        for i,j in np.ndindex(l.shape):
            ax.text(j,i,f"{l[i,j]:.2f}",ha="center",va="center",
                    color="white" if abs(l[i,j])>.64 else "#172d4d",fontsize=9)
        ax.axhline(3.5,color="white",lw=2);ax.axhline(7.5,color="white",lw=2)
    fig.colorbar(im,ax=axes.ravel().tolist(),label="Promax pattern loading",shrink=.81)
    fig.suptitle("The same clusters appear in the held-out simulated records",fontweight="bold")
    fig.savefig(dest/"squidwards-efa-loadings.svg",metadata={"Date":None},bbox_inches="tight")
    if show: plt.show()
    plt.close(fig)

# %% Publication-ready, reproducible tables and interpretation
def format_report(m, figure_base="../figures"):
    anchors=[f"{v:.3f}" for v in m["holdout_congruence"]]
    lines=[
      "# Squidward’s Brewery: exploratory factor analysis with synthetic data",
      "",
      "> **Teaching example only.** The brewery and all 600 records are fictional. This is a separate dataset from the seven-question descriptive walk-through. No submitted practice-survey records were used.",
      "",
      '## Executive summary: what might be happening in the taproom?\n\n**Guests may be rating three different parts of the experience: how staff treat them, how the room feels, and whether the menu works for them.** If the same patterns turned up in a real survey, a single satisfaction score could hide which part needs attention. The simulation recovered the three groups we built into it; it does **not** show what guests liked least, what drove repeat visits, or which change is worth paying for.\n\n| Plausible story | Why it fits the pattern | Low-cost way to check |\n| --- | --- | --- |\n| Staff make unfamiliar choices feel easier. | Feeling welcomed, getting help, getting clear explanations and getting prompt service group together. A busy shift could also make all four ratings move together. | Try a short welcome and offer to explain one unfamiliar option on comparable shifts. Track ease of getting help and whether newcomers order or return. |\n| Some people want a place where they can comfortably talk. | Seating, conversation, temperature and navigation group together. A crowded night could explain several of them at once. | Try one clearly marked quiet seating area. Compare how easily guests report holding a conversation, and check whether they choose that area again. |\n| The menu may be harder to navigate than it needs to be. | Finding something suitable and comparing options group with variety and the mix of familiar and new choices. That could be about how choices are presented, not how many drinks are available. | Rewrite one menu with clearer categories and tasting notes, without changing the drinks. See whether guests find a suitable choice faster. |\n\n**How to read the technical results:** A *factor* is a pattern shared by several answers. A *loading* tells you how closely an item aligns with that pattern after accounting for the other factors. For example, `0.86` for ease of getting help means it aligns strongly with Welcome; it does **not** mean 86% of respondents were happy. *Communality* is the share of an item’s modeled variation explained by the three factors together. *Congruence* checks whether the item pattern looks similar in the held-out sample, not whether it predicts customer behavior. To prioritize, look next at low-scoring items, comments and observed behavior. Then test one inexpensive change at a time.',
      "", "## Technical result", "",
      f"**Result.** Parallel analysis retained **{m['retained']} factors**. Promax rotation revealed the intended Welcome, Comfort and Choice clusters in the exploratory sample. Independently refitting the same three-factor model to the held-out records yielded Tucker congruences of **{', '.join(anchors)}** (matched signs and factor order).",
      "",
      "## What the questions were",
      "",
      "All items use: 1 Strongly disagree; 2 Disagree; 3 Neither agree nor disagree; 4 Agree; 5 Strongly agree. These ratings were simulated as 12 separate ordered columns. Do not substitute the original single questions about visits, snacks or AI interest.",
      "",
      "| Item | Statement |",
      "| --- | --- |",
      *[f"| `{key}` | {value} |" for key,value in ITEMS.items()],
      "",
      "## How the analysis was done",
      "",
      f"1. Simulate positively correlated latent dimensions with fixed RNG seed {SEED}. Apply item-specific thresholds to continuous propensities to produce five ordered response categories. Split the 600 independent records into 360 exploratory and 240 held-out rows before fitting.",
      "2. Estimate two-step polychoric correlations under a latent bivariate-normal threshold model. Category thresholds come from observed marginal proportions; the pairwise likelihood estimates dependence. Positive-definite repair is checked and reported, not hidden.",
      f"3. Run ordinal parallel analysis: independently permute each column {PERMUTATIONS} times, preserve its category frequencies, recompute the same polychoric and squared-multiple-correlation reduced spectra, and compare the observed roots to the 95th percentile at each position. Retain the consecutive leading roots that clear it.",
      "4. Fit iterated principal-axis factoring and rotate with oblique Promax (power 4) so the factors may correlate. Compare the signed item pattern with an independent fit on held-out synthetic rows, fixing the factor count and aligning columns by maximum absolute Tucker congruence.",
      "",
      f"![Scree chart showing three leading observed roots above the shuffled ordinal null]({figure_base}/squidwards-efa-scree.svg)",
      "",
      "| Position | Observed common-factor root | Shuffled 95th percentile | Retained |",
      "| ---: | ---: | ---: | :--- |",
      *[f"| {i+1} | {a:.3f} | {b:.3f} | {'Yes' if i<m['retained'] else 'No'} |" for i,(a,b) in enumerate(zip(m["spectrum"],m["null_95"]))],
      "",
      "## Rotated loadings",
      "",
      f"![Heatmaps of exploratory and holdout pattern coefficients for the 12 items and three factors]({figure_base}/squidwards-efa-loadings.svg)",
      "",
      "| Item | Welcome | Comfort | Choice | Communality |",
      "| --- | ---: | ---: | ---: | ---: |",
      *[f"| {key} | " + " | ".join(f"{v:.2f}" for v in [*row,h2]) + " |" for key,row,h2 in zip(ITEMS,m["loadings"],m["communalities"])],
      "",
      "These are **pattern coefficients** from an oblique model, not item-factor correlations. Communality is the fraction of the item’s modeled latent-response variance accounted for by the common factors. Names describe the item content; the model does not supply the names.",
      "",
      "## Diagnostics and limits",
      "",
      f"- Smallest response-category count per item: {m['train_min_category_count']} (exploration), {m['holdout_min_category_count']} (holdout). Overall KMO: {m['kmo'][0]:.3f} and {m['kmo'][1]:.3f}. Smallest raw correlation-matrix eigenvalues: {m['smallest_eigenvalue_raw'][0]:.3f} and {m['smallest_eigenvalue_raw'][1]:.3f}.",
      f"- Off-diagonal RMS residual: {m['rms_residual'][0]:.3f} and {m['rms_residual'][1]:.3f}. Principal-axis iterations: {m['paf_iterations'][0]} and {m['paf_iterations'][1]}. Positive-definite repairs: observed {sum(m['covariance_repairs'])}/2, null {m['null_repairs']}/{m['permutations']}.",
      f"- Exploratory factor correlations: Welcome–Comfort {m['factor_correlations'][0][1]:.2f}, Welcome–Choice {m['factor_correlations'][0][2]:.2f}, Comfort–Choice {m['factor_correlations'][1][2]:.2f}. The rotation allows correlations; it does not force the factors to be independent.",
      "- This tutorial recovers structure we intentionally put into synthetic data. Replication across two simulated splits is a stability check, not confirmatory factor analysis, external validation, evidence of a real construct or proof that any recorded practice answers behave similarly. In real work, verify item wording, missingness, sparse categories, factor retention and plausible alternatives before attempting confirmatory validation.",
      "",
      "Methods: [Olsson (1979), two-step polychoric estimation](https://doi.org/10.1007/BF02296207) · [Horn (1965), parallel analysis](https://doi.org/10.1007/BF02289447).",
    ]
    return "\n".join(lines)+"\n"

def run(out,show=False):
    directories={n:Path(out)/n for n in ("assets","figures","references")}
    for d in directories.values(): d.mkdir(parents=True,exist_ok=True)
    x=simulate()
    m=analyze(x)
    write_csv(x,directories["assets"]/"squidwards-efa-synthetic.csv")
    (directories["assets"]/"squidwards-efa-results.json").write_text(json.dumps(m,indent=2)+"\n",encoding="utf-8")
    write_figures(m,directories["figures"],show=show)
    (directories["references"]/"squidwards-factor-analysis.md").write_text(format_report(m),encoding="utf-8")
    return m

if __name__ == "__main__":
    import argparse
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out-dir",type=Path,required=True)
    args=parser.parse_args()
    m=run(args.out_dir)
    print(f"Synthetic EFA: {m['retained']} factors; holdout congruence {m['holdout_congruence']}")
