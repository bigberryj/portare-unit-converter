"""Current-catalog title regressions; execute in the blankets browser harness scope."""
from collections import Counter
import json,time
from typing import TYPE_CHECKING,Any
from pathlib import Path
if TYPE_CHECKING:
 cdp: Any
 js: Any
 goto_url: Any
 wait_for_load: Any
 toggle_button: Any
 metric: Any
 OUT: Path
def run_title_regressions():
 checks=[]
 for width,height,name in [(1440,1000,'desktop'),(390,844,'phone')]:
  cdp('Emulation.setDeviceMetricsOverride',width=width,height=height,deviceScaleFactor=1,mobile=name=='phone')
  for slug,start in [('the-portable-folding-table','Dining 30'),('the-portable-round-table','Dining 60')]:
   def check(ok,label):
    if not ok:raise AssertionError(name+': '+slug+': '+label)
    checks.append(name+': '+slug+': '+label)
   js('localStorage.removeItem("puc_unit")');goto_url('https://portare.up.railway.app/product/'+slug+'/');wait_for_load();time.sleep(.4)
   titles=js('Array.from(document.querySelectorAll("h1,h2,h3,.brz-wp-title-content")).map(e=>e.textContent)')
   sources=[s for s in titles if s.startswith(start)]
   check(bool(sources),'current authored title copies found (operator-renamed titles, not obsolete fixtures)')
   check(js('Array.from(document.scripts).some(s=>s.src.includes("converter.js?ver=0.1.5"))'),'installed 0.1.5 asset')
   toggle_button();texts=Counter(js('Array.from(document.querySelectorAll("h1,h2,h3,.brz-wp-title-content")).map(e=>e.textContent)'))
   check(all(texts[metric(s)]>=n for s,n in Counter(sources).items()),'all title copies convert dimensions while retaining seats')
   toggle_button();texts=Counter(js('Array.from(document.querySelectorAll("h1,h2,h3,.brz-wp-title-content")).map(e=>e.textContent)'))
   check(all(texts[s]>=n for s,n in Counter(sources).items()),'all current title copies restore exact inches')
   errors=js('window.__pucQAErrors');baseline=set(json.loads((OUT/'brizy-baseline.json').read_text())['errors'])
   check(isinstance(errors,list) and all(e in baseline for e in errors),'no new frontend exceptions')
 report={'checks':checks,'count':len(checks)};(OUT/'titles.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
