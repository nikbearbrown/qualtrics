"""Rebuild and compare the fixed-seed factor lesson and its notebook entry point."""
import csv,json,os,re,sys,tempfile
from pathlib import Path
from xml.etree import ElementTree
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
import squidwards_factor_analysis as efa

root=Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory() as folder:
    out=Path(folder)
    x=efa.simulate()
    assert x.shape==(600,12)
    # Real likelihood checks: a simulated pair should estimate the imposed relationship.
    rng=np.random.default_rng(21)
    z=rng.multivariate_normal([0,0],[[1,.65],[.65,1]],5000)
    ordinal=1+(z[:,:,None]>np.array([-1,-.4,.3,1])[None,None,:]).sum(axis=2)
    thresholds=[efa.ndtri(np.cumsum(np.bincount(col,minlength=6)[1:])[:-1]/len(col)) for col in ordinal.T]
    assert abs(efa.pair_rho(*ordinal.T,*thresholds)-.65)<.045
    assert abs(efa.pair_rho(ordinal[:,0],rng.permutation(ordinal[:,1]),*thresholds))<.06
    release=json.loads((root/"assets/squidwards-efa-results.json").read_text())
    notebook=json.loads((root/"assets/squidwards-factor-analysis.ipynb").read_text())
    outputs=[]; ns={}
    from unittest.mock import patch
    import IPython.display
    with patch.object(IPython.display,"display", side_effect=lambda x: outputs.append(type(x).__name__)), patch("tempfile.mkdtemp",return_value=folder):
        for cell in notebook["cells"]:
            if cell["cell_type"]=="code":
                exec(compile("".join(cell["source"]), "<notebook>", "exec"),ns)
    result=json.loads((out/"assets/squidwards-efa-results.json").read_text())
    for key in ("loadings","holdout_congruence","null_95","spectrum"):
        assert np.allclose(release[key],result[key],atol=1e-7)
    assert result["retained"]==3 and result["covariance_repairs"]==[False,False]
    assert (np.asarray(result["holdout_congruence"])>.97).all()
    assert outputs.count("SVG")==2
    for f in (out/"figures").glob("*.svg"):
        ElementTree.parse(f)
    report=(out/"references/squidwards-factor-analysis.md").read_text()
    for name in re.findall(r"!\[[^\]]+\]\(([^)]+)\)",report):
        assert (out/"references"/name).exists()
    with (out/"assets/squidwards-efa-synthetic.csv").open() as f:
        rows=list(csv.DictReader(f))
        assert len(rows)==600 and len({r["synthetic_id"] for r in rows})==600
        assert sum(r["split"]=="holdout" for r in rows)==240
print("PASS: likelihood checks, 3 factors, matching release and notebook metrics, 2 valid SVGs, 600 unique synthetic IDs.")
