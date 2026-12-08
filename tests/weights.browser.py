"""Run run_weight_viewport(...) inside Hermes browser_exec (public pages only)."""
import json,re,time,base64
from decimal import Decimal,ROUND_HALF_UP
from pathlib import Path
from collections import Counter
from typing import TYPE_CHECKING,Any
if TYPE_CHECKING:
 js: Any
 cdp: Any
 goto_url: Any
 wait_for_load: Any
 click_at_xy: Any
 capture_screenshot: Any
ROOT=Path('/home/byron/projects/portare-unit-converter');OUT=ROOT/'evidence/weights-0.1.6'
URL='https://portare.up.railway.app/product/the-portable-folding-table/'
def expected_weight(source):
 value=Decimal(re.sub(r'\s*lbs?\.?\s*$','',source,flags=re.I))*Decimal('0.45359237')
 return format(value.quantize(Decimal('0.1'),rounding=ROUND_HALF_UP).normalize(),'f')+' kg'
def click_units():
 point=js('(()=>{const e=Array.from(document.querySelectorAll("[data-puc-toggle]")).find(e=>{const r=e.getBoundingClientRect();return r.width&&r.height&&r.top>=0&&r.bottom<=innerHeight&&r.left>=0&&r.right<=innerWidth;});if(!e)throw Error("No visible units button");const r=e.getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2];})()');click_at_xy(*point)
def run_weight_viewport(width,height,name):
 checks=[]
 def check(ok,label):
  if not ok:raise AssertionError(name+': '+label)
  checks.append(name+': '+label)
 goto_url(URL);wait_for_load();js('__pucInstance.setUnit("in")')
 cdp('Emulation.setDeviceMetricsOverride',width=width,height=height,deviceScaleFactor=1,mobile=name=='phone')
 cdp('Page.addScriptToEvaluateOnNewDocument',source='window.__pucWeightErrors=[];addEventListener("error",e=>{if(e.error)__pucWeightErrors.push(String(e.error.stack||e.error))});addEventListener("unhandledrejection",e=>__pucWeightErrors.push(String(e.reason?.stack||e.reason)));')
 goto_url('about:blank');goto_url(URL);wait_for_load();time.sleep(.4)
 cases=json.loads((OUT/'before.json').read_text());before=Counter(js('Array.from(document.querySelectorAll("td")).map(e=>e.textContent)'))
 check(js('__pucInstance.getUnit()')=='in','original imperial state loads')
 check(js('Array.from(document.scripts).some(s=>s.src.includes("converter.js?ver=0.1.6"))'),'normal URL loads installed 0.1.6')
 check(all(before[s]>=n for s,n in Counter(cases).items()),'all actual pound labels present')
 labels=js('PUCConfig.labels');values=js('Array.from(document.querySelectorAll("input,select,textarea")).map(e=>e.value)');links=js('Array.from(document.querySelectorAll("a[href]")).map(e=>e.getAttribute("href"))')
 click_units();check(js('__pucInstance.getUnit()')=='cm','physical button selects metric mode')
 cells=Counter(js('Array.from(document.querySelectorAll("td")).map(e=>e.textContent)'))
 for source,count in Counter(cases).items():check(cells[expected_weight(source)]>=count,'converts '+source+' -> '+expected_weight(source))
 check(js('Array.from(document.querySelectorAll("h1,h2,h3")).some(e=>e.textContent.includes("76.2")&&e.textContent.includes("182.9")&&e.textContent.includes("seats 6"))'),'length and seating-title regression still correct')
 check(js('Array.from(document.querySelectorAll("input,select,textarea")).map(e=>e.value)')==values,'all existing form values unchanged')
 check(js('Array.from(document.querySelectorAll("a[href]")).map(e=>e.getAttribute("href"))')==links,'all link targets unchanged')
 check(js('PUCConfig.labels')==labels and js('Array.from(document.querySelectorAll("[data-puc-toggle]")).every(e=>e.textContent===PUCConfig.labels.cm)'),'custom labels preserved and controls synchronized')
 check(js('Array.from(document.querySelectorAll("[data-puc-toggle]")).every(e=>e.getAttribute("aria-label").includes("kilograms"))'),'accessible controls announce kilograms')
 click_units();cells=Counter(js('Array.from(document.querySelectorAll("td")).map(e=>e.textContent)'))
 check(all(cells[s]>=n for s,n in Counter(cases).items()),'all pound labels restore exactly')
 for _ in range(2):click_units();click_units()
 cells=Counter(js('Array.from(document.querySelectorAll("td")).map(e=>e.textContent)'));check(all(cells[s]>=n for s,n in Counter(cases).items()),'repeated toggles introduce no drift')
 click_units();goto_url('about:blank');goto_url(URL);wait_for_load();time.sleep(.3)
 cells=Counter(js('Array.from(document.querySelectorAll("td")).map(e=>e.textContent)'));check(js('__pucInstance.getUnit()')=='cm' and all(cells[expected_weight(s)]>=n for s,n in Counter(cases).items()),'remembered metric mode converts all weights after navigation')
 target=expected_weight(cases[0]);js('Array.from(document.querySelectorAll("td")).find(e=>e.textContent==='+json.dumps(target)+').scrollIntoView({block:"center"})');time.sleep(.3)
 check(js('(()=>{const e=Array.from(document.querySelectorAll("td")).find(e=>e.textContent==='+json.dumps(target)+');const r=e.getBoundingClientRect(),h=document.elementFromPoint(r.left+r.width/2,r.top+r.height/2);return r.width>0&&r.top>=0&&r.bottom<=innerHeight&&(h===e||e.contains(h));})()'),'real kilogram table cell visible and unobscured')
 if name=='phone':check(js('document.documentElement.scrollWidth<=innerWidth+1'),'no horizontal page overflow')
 (OUT/(name+'.png')).write_bytes(base64.b64decode(cdp('Page.captureScreenshot',format='png')['data']));print(capture_screenshot())
 errors=js('window.__pucWeightErrors');baseline=set(json.loads((ROOT/'evidence/blankets-0.1.5/brizy-baseline.json').read_text())['errors'])
 check(isinstance(errors,list) and all(e in baseline for e in errors),'no new exceptions; only independently confirmed screenshot baseline allowed')
 report={'checks':checks,'count':len(checks),'weight_count':len(cases),'baseline_errors':errors}
 (OUT/(name+'.json')).write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
