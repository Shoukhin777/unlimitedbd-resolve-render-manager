# Created and owned by Shoukhin.
import json,re,math
from pathlib import Path
def ident(x):
    if not isinstance(x,str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,63}",x):raise ValueError("invalid identifier")
    return x
def integer(x,lo=0,hi=10**9):
    if type(x) is not int or not lo<=x<=hi:raise ValueError("integer outside bounds")
    return x
def rows(x,n=256):
    if not isinstance(x,list) or len(x)>n:raise ValueError("invalid array")
    return x
def text(x,n=200):
    if not isinstance(x,str) or not x.strip() or len(x)>n or any(ord(c)<32 for c in x):raise ValueError("invalid text")
    return x
def resolve_app():
    import DaVinciResolveScript as sdk
    app=sdk.scriptapp("Resolve")
    if not app:raise RuntimeError("Resolve scripting unavailable")
    return app
def project(app):
    pm=app.GetProjectManager();p=pm.GetCurrentProject() if pm else None
    if not p:raise RuntimeError("no active project")
    return p
def status(x):
    i=ident(x["id"]);s=x["status"];c=x["completion"]
    if not isinstance(s,str) or len(s)>100 or (c is not None and (type(c) not in (int,float) or not math.isfinite(c) or not 0<=c<=100)):raise ValueError("invalid status")
    normalized={"Complete":"complete","Completed":"complete","Rendering":"rendering","Failed":"failed","Cancelled":"cancelled","Ready":"queued"}.get(s,"unknown")
    if normalized=="complete" and c is not None and c!=100:normalized="unknown"
    return {"id":i,"state":normalized,"completion":c}
def run(d):
    jobs=[status(x) for x in rows(d["jobs"],1000)]
    if len({x["id"] for x in jobs})!=len(jobs):raise ValueError("duplicate job")
    return {"jobs":jobs,"all_complete":bool(jobs) and all(x["state"]=="complete" for x in jobs)}
def inspect(app):
    p=project(app);out=[]
    for x in rows(p.GetRenderJobList(),1000):
        i=ident(x["JobId"]);s=p.GetRenderJobStatus(i)
        out.append({"id":i,"status":s.get("JobStatus","Unknown"),"completion":s.get("CompletionPercentage")})
    return dict(run({"jobs":out}),rendering_in_progress=bool(p.IsRenderingInProgress()))
def enqueue(d,app,directory):
    name=text(d["project"],100);timeline=text(d["timeline"],100);filename=ident(d["filename"])
    p=project(app);t=p.GetCurrentTimeline()
    if not t or p.GetName()!=name or t.GetName()!=timeline or p.IsRenderingInProgress():raise ValueError("scratch project or timeline mismatch")
    root=Path(directory).resolve()
    if root.exists():raise ValueError("fresh output directory required")
    root.mkdir(exist_ok=False)
    if not p.SetRenderSettings({"TargetDir":str(root),"CustomName":filename,"SelectAllFrames":True}):raise RuntimeError("settings refused")
    i=ident(p.AddRenderJob())
    if not any(x.get("JobId")==i for x in rows(p.GetRenderJobList(),1000)):raise RuntimeError("queue result uncertain")
    return {"queued":True,"job_id":i,"started":False}
