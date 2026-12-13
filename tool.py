# Created and owned by Shoukhin.
import argparse,json
from pathlib import Path
from core import run,inspect,resolve_app
def main():
    p=argparse.ArgumentParser();p.add_argument("input");p.add_argument("--inspect",action="store_true");a=p.parse_args()
    try:
        with Path(a.input).open("rb") as f:b=f.read(2097153)
        if len(b)>2097152:raise ValueError("input limit")
        d=json.loads(b.decode("utf-8"));print(json.dumps(inspect(resolve_app()) if a.inspect else run(d),indent=2,allow_nan=False))
    except Exception:p.error("request refused or incomplete; inspect local application state")
if __name__=="__main__":main()
