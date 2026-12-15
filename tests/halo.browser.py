"""Public installed homepage halo verification via browser_exec."""
import time,json
from pathlib import Path
from typing import TYPE_CHECKING,Any
if TYPE_CHECKING:
 js:Any
 cdp:Any
 goto_url:Any
 wait_for_load:Any
 capture_screenshot:Any
 click_at_xy:Any
ROOT=Path('/home/byron/projects/portare-unit-converter-halo')
OUT=ROOT/'evidence/halo-0.1.8'
OUT.mkdir(exist_ok=True,parents=True)
RECORDER='''window.__halo={starts:[],ends:[],samples:[]};
addEventListener('animationstart',e=>{if(e.animationName!=='puc-intro-halo')return;__halo.starts.push({name:e.animationName,pseudo:e.pseudoElement,time:performance.now()});[250,900,2200,4300].forEach(ms=>setTimeout(()=>{let s=getComputedStyle(e.target,'::after'),r=e.target.getBoundingClientRect();__halo.samples.push({ms,opacity:s.opacity,animation:s.animationName,iterations:s.animationIterationCount,pointer:s.pointerEvents,rect:r.toJSON()})},ms));});
addEventListener('animationend',e=>{if(e.animationName==='puc-intro-halo')__halo.ends.push({elapsed:e.elapsedTime,pseudo:e.pseudoElement})});'''
def run_halo(name,width,height):
 checks=[]
 def check(ok,label):
  if not ok:raise AssertionError(name+': '+label)
  checks.append(label)
 cdp('Emulation.setDeviceMetricsOverride',width=width,height=height,deviceScaleFactor=1,mobile=name=='phone')
 cdp('Emulation.setEmulatedMedia',features=[{'name':'prefers-reduced-motion','value':'no-preference'}])
 hook=cdp('Page.addScriptToEvaluateOnNewDocument',source=RECORDER)['identifier']
 try:
  goto_url('about:blank');goto_url('https://portare.up.railway.app/');wait_for_load();time.sleep(4.6)
  report=js('__halo');check(js('Array.from(document.querySelectorAll("link[rel=stylesheet]")).some(e=>e.href.includes("converter.css?ver=0.1.8"))'),'installed 0.1.8 CSS on normal homepage')
  check(len(report['starts'])==len(report['ends'])==1,'one initial animation starts and ends')
  check(report['ends'][0]['elapsed']==4,'finishes at four seconds')
  check(any(float(s['opacity'])>.2 for s in report['samples'] if s['ms']<4000),'halo actually visible during initial cue')
  check(report['samples'][-1]['opacity']=='0','halo fully invisible afterward')
  check(all(s['iterations']=='1' and s['pointer']=='none' for s in report['samples']),'finite decorative layer cannot intercept clicks')
  rects=[s['rect'] for s in report['samples']];check(all(r==rects[0] for r in rects),'no button movement or resizing during animation')
  before=js('__pucInstance.getUnit()');point=js('(()=>{let e=document.querySelector(".puc-floating .puc-control"),r=e.getBoundingClientRect();return [r.x+r.width/2,r.y+r.height/2]})()');click_at_xy(*point);time.sleep(.4)
  check(js('__pucInstance.getUnit()')!=before,'physical button click still changes units')
  js('__pucInstance.refresh()');time.sleep(.3);check(js('__halo.starts.length')==1 and js('getComputedStyle(document.querySelector(".puc-control"),"::after").opacity')=='0','toggle and refresh do not restart halo')
  check(js('document.documentElement.scrollWidth<=innerWidth+1'),'no horizontal overflow')
  # Use the actual installed animation at a fixed frame for visual inspection only.
  js('document.getAnimations().filter(a=>a.animationName==="puc-intro-halo").forEach(a=>{a.pause();a.currentTime=720;})');time.sleep(.15);print(capture_screenshot())
  cdp('Emulation.setEmulatedMedia',features=[{'name':'prefers-reduced-motion','value':'reduce'}]);goto_url('about:blank');goto_url('https://portare.up.railway.app/');wait_for_load()
  check(js('__halo.starts.length')==0 and js('getComputedStyle(document.querySelector(".puc-control"),"::after").animationName')=='none','reduced-motion homepage has no animation')
  cdp('Emulation.setEmulatedMedia',features=[{'name':'prefers-reduced-motion','value':'no-preference'}]);goto_url('about:blank');goto_url('https://portare.up.railway.app/features/');wait_for_load()
  check(js('__halo.starts.length')==0 and js('getComputedStyle(document.querySelector(".puc-control"),"::after").animationName')=='none','non-homepage has no halo')
  check(js('PortareUnitConverter.convertText("34 lbs/cu.ft")')=='544.6 kg/m³','shipped density parser regression (no density label in current Features content)')
  js('__pucInstance.setUnit("in")')
  result={'checks':checks,'count':len(checks),'initial_timing':report};(OUT/(name+'.json')).write_text(json.dumps(result,indent=2));print(json.dumps(result,indent=2))
 finally:cdp('Page.removeScriptToEvaluateOnNewDocument',identifier=hook)
