"""Execute with browser_exec; public pages, no WordPress data writes."""
from pathlib import Path
from decimal import Decimal,ROUND_HALF_UP
import json,re,time
from typing import TYPE_CHECKING,Any
if TYPE_CHECKING:
 js: Any
 cdp: Any
 goto_url: Any
 wait_for_load: Any
 click_at_xy: Any
 capture_screenshot: Any
ROOT=Path('/home/byron/projects/portare-unit-converter-density')
OUT=ROOT/'evidence/density-0.1.7'
SOURCES=json.loads((OUT/'before.json').read_text())
def rounded(n,f):return format((Decimal(n)*f).quantize(Decimal('.1'),rounding=ROUND_HALF_UP).normalize(),'f')
def expected(s):
 s=re.sub(r'(\d+) lbs/cu\.ft(?:\.(?!\w))?',lambda m:rounded(m[1],Decimal('0.45359237')/Decimal('0.3048')**3)+' kg/m³',s)
 s=re.sub(r'(\d+)lbs',lambda m:rounded(m[1],Decimal('0.45359237'))+' kg',s)
 return re.sub(r'(\d+)"',lambda m:rounded(m[1],Decimal('2.54'))+' cm',s)
def texts():return js('(()=>{let w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT),a=[],n;while(n=w.nextNode())if(/(?:lbs?\\s*\\/\\s*cu|kg\\/m³)/i.test(n.nodeValue))a.push(n.nodeValue);return a})()')
def unitclick():
 x,y=js('(()=>{const e=document.querySelector(".puc-floating [data-puc-toggle]"),r=e.getBoundingClientRect();return [r.x+r.width/2,r.y+r.height/2]})()');click_at_xy(x,y);time.sleep(.2)
def run_density(width,height,name):
 checks=[]
 def check(ok,label):
  if not ok:raise AssertionError(name+': '+label)
  checks.append(label)
 cdp('Emulation.setDeviceMetricsOverride',width=width,height=height,deviceScaleFactor=1,mobile=name=='phone')
 cdp('Page.addScriptToEvaluateOnNewDocument',source='window.__densityErrors=[];addEventListener("error",e=>__densityErrors.push(String(e.error?.stack||e.message)));addEventListener("unhandledrejection",e=>__densityErrors.push(String(e.reason?.stack||e.reason)));')
 goto_url('about:blank');goto_url('https://portare.up.railway.app/features/');wait_for_load();time.sleep(.4)
 js('__pucInstance.setUnit("in")')
 check(js('Array.from(document.scripts).some(s=>s.src.includes("converter.js?ver=0.1.7"))'),'normal URL loads 0.1.7')
 check(texts()==SOURCES,'all four authored density labels present')
 before=js('Array.from(document.querySelectorAll("input,select,textarea")).map(e=>e.value)')
 links=js('Array.from(document.querySelectorAll("a[href]")).map(e=>e.getAttribute("href"))')
 unitclick();check(js('__pucInstance.getUnit()')=='cm','physical click selects metric')
 converted=texts()
 for source,target in zip(SOURCES,map(expected,SOURCES)):check(target in converted,'whole density/mass/dimensions label: '+target)
 check(js('Array.from(document.querySelectorAll("input,select,textarea")).map(e=>e.value)')==before,'form values unchanged')
 check(js('Array.from(document.querySelectorAll("a[href]")).map(e=>e.getAttribute("href"))')==links,'link targets unchanged')
 unitclick();check(texts()==SOURCES,'exact imperial restoration')
 unitclick();unitclick();check(texts()==SOURCES,'repeat toggles do not drift')
 unitclick();goto_url('about:blank');goto_url('https://portare.up.railway.app/features/');wait_for_load();time.sleep(.3)
 check(texts()==list(map(expected,SOURCES)),'remembered metric navigation converts all four')
 js('(()=>{let w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT),n;while(n=w.nextNode())if(n.nodeValue.includes("544.6 kg/m³")){n.parentElement.scrollIntoView({block:"center"});break;}})()');time.sleep(.3)
 check(js('(()=>{let w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT),n;while(n=w.nextNode())if(n.nodeValue.includes("544.6 kg/m³")){let e=n.parentElement,range=document.createRange();range.selectNodeContents(e);let r=range.getClientRects()[0],h=document.elementFromPoint(r.x+r.width/2,r.y+r.height/2);return r.top>=0&&r.bottom<=innerHeight&&(h===e||e.contains(h));}return false})()'),'34-pound density visible and unobscured')
 check(js('document.documentElement.scrollWidth<=innerWidth+1'),'no page overflow')
 print(capture_screenshot())
 errors=js('window.__densityErrors');baseline=json.loads((ROOT/'evidence/blankets-0.1.5/brizy-baseline.json').read_text())['errors']
 check(isinstance(errors,list) and all(e in baseline for e in errors),'no new exceptions beyond exact known builder baseline')
 js('__pucInstance.setUnit("in")')
 report={'viewport':name,'checks':checks,'count':len(checks),'metric_labels':converted}
 (OUT/(name+'.json')).write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
