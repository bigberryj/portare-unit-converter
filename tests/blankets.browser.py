"""Hermes browser_exec harness (new_tab/goto_url/js/cdp/click_at_xy helpers).
Run each viewport with run_viewport(width, height, name); results append per shard.
Public-page checks only: no admin session, setting save or quote submission.
"""
import json,re,time
from typing import TYPE_CHECKING,Any
if TYPE_CHECKING:
 js: Any
 cdp: Any
 goto_url: Any
 wait_for_load: Any
 click_at_xy: Any
 capture_screenshot: Any
from decimal import Decimal,ROUND_HALF_UP
from pathlib import Path
ROOT=Path('/home/byron/projects/portare-unit-converter')
OUT=ROOT/'evidence/blankets-0.1.5'
URL='https://portare.up.railway.app/product/custom-credenzas-for-storage-of-folding-event-furniture/#protectiveblankets'
def metric(source):
 def number(m):return format((Decimal(m.group(1))*Decimal('2.54')).quantize(Decimal('0.1'),rounding=ROUND_HALF_UP).normalize(),'f')+' cm'
 return re.sub(r'cm([x×])\s*',r'cm \1 ',re.sub(r'(\d+(?:\.\d+)?)["″”]',number,source))
def toggle_button():
 xy=js('(()=>{const e=Array.from(document.querySelectorAll("[data-puc-toggle]")).find(e=>{const r=e.getBoundingClientRect();return r.width&&r.height&&r.top>=0&&r.bottom<=innerHeight&&r.left>=0&&r.right<=innerWidth;});if(!e)throw Error("No visible units control");const r=e.getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2];})()')
 click_at_xy(*xy)
def run_viewport(width,height,name):
 checks=[]
 baseline=set(json.loads((OUT/'brizy-baseline.json').read_text())['errors'])
 def check(ok,label):
  if not ok:raise AssertionError(name+': '+label)
  checks.append(name+': '+label)
 cdp('Emulation.setDeviceMetricsOverride',width=width,height=height,deviceScaleFactor=1,mobile=name=='phone')
 cdp('Page.addScriptToEvaluateOnNewDocument',source='window.__pucQAErrors=[];addEventListener("error",e=>{if(e.error)__pucQAErrors.push(String(e.error.stack||e.error));});addEventListener("unhandledrejection",e=>__pucQAErrors.push(String(e.reason?.stack||e.reason)));')
 js('localStorage.removeItem("puc_unit")');goto_url('about:blank');goto_url(URL);wait_for_load();time.sleep(.6)
 check(js('window.__pucInstance?.getUnit()')=='in','fresh page starts in inches')
 check(js('Array.from(document.scripts).filter(s=>s.src.includes("assets/converter.js?ver=0.1.5")).length')==1,'normal reported URL loads installed 0.1.5 asset')
 check(int(js('PUCConfig.decimals'))==1,'saved one-decimal precision preserved')
 cases=json.loads((OUT/'before.json').read_text());sources=[c['source'] for c in cases]
 texts=js('Array.from(document.querySelectorAll("span")).filter(e=>!e.querySelector("span")).map(e=>e.textContent)')
 check(all(s in texts for s in sources),'all captured blanket descriptions remain authored in inches')
 links=js('Array.from(document.querySelectorAll("a[href]")).map(e=>e.getAttribute("href"))')
 toggle_button();check(js('__pucInstance.getUnit()')=='cm','real control switches to metric')
 texts=js('Array.from(document.querySelectorAll("span")).filter(e=>!e.querySelector("span")).map(e=>e.textContent)')
 for source in sources:check(metric(source) in texts,'converts '+source+' -> '+metric(source))
 check(js('Array.from(document.querySelectorAll("a[href]")).map(e=>e.getAttribute("href"))')==links,'all page link targets unchanged')
 target=metric('24” square cocktail table')
 js('Array.from(document.querySelectorAll("span")).find(e=>e.textContent==='+json.dumps(target)+').scrollIntoView({block:"center"})');time.sleep(.5)
 check(js('(()=>{const e=Array.from(document.querySelectorAll("span")).find(e=>e.textContent==='+json.dumps(target)+');const r=e.getBoundingClientRect(),h=document.elementFromPoint(r.left+r.width/2,r.top+r.height/2);return r.top>=0&&r.bottom<=innerHeight&&(h===e||e.contains(h));})()'),'24-inch example visible and unobscured')
 import base64
 (OUT/(name+'.png')).write_bytes(base64.b64decode(cdp('Page.captureScreenshot',format='png')['data']))
 print(capture_screenshot())
 toggle_button();texts=js('Array.from(document.querySelectorAll("span")).filter(e=>!e.querySelector("span")).map(e=>e.textContent)')
 check(all(s in texts for s in sources),'every description restores original inches exactly')
 for _ in range(2):toggle_button();toggle_button()
 texts=js('Array.from(document.querySelectorAll("span")).filter(e=>!e.querySelector("span")).map(e=>e.textContent)')
 check(all(s in texts for s in sources),'repeated toggles have no rounding drift')
 errors_before=js('window.__pucQAErrors')
 check(isinstance(errors_before,list) and all(e in baseline for e in errors_before),'no new exceptions before reload; exact screenshot-only Brizy baseline recorded')
 toggle_button();goto_url('about:blank');goto_url(URL);wait_for_load();time.sleep(.4)
 texts=js('Array.from(document.querySelectorAll("span")).filter(e=>!e.querySelector("span")).map(e=>e.textContent)')
 check(js('__pucInstance.getUnit()')=='cm' and all(metric(s) in texts for s in sources),'remembered metric mode converts whole list after reload')
 errors_after=js('window.__pucQAErrors')
 check(isinstance(errors_after,list) and all(e in baseline for e in errors_after),'no new exceptions after reload')
 if name=='phone':check(js('document.documentElement.scrollWidth<=innerWidth+1'),'no horizontal page overflow')
 report={'checks':checks,'count':len(checks),'cases':[{'source':s,'metric':metric(s)} for s in sources],'baseline_errors_before_reload':errors_before,'baseline_errors_after_reload':errors_after}
 (OUT/(name+'.json')).write_text(json.dumps(report,ensure_ascii=False,indent=2))
 print(json.dumps(report,ensure_ascii=False,indent=2))
