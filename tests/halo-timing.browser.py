"""Installed public-page 10s/3s finite halo verification; run in browser_exec."""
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
ROOT=Path('/home/byron/projects/portare-unit-converter-halo-timing')
OUT=ROOT/'evidence/halo-0.1.9';OUT.mkdir(exist_ok=True,parents=True)
RECORDER='''window.__halo={starts:[],ends:[],iterations:[],samples:[]};
addEventListener('animationstart',e=>{if(e.animationName!=='puc-intro-halo')return;__halo.starts.push({pseudo:e.pseudoElement});let s=getComputedStyle(e.target,'::after'),total=parseFloat(s.animationDuration)*parseFloat(s.animationIterationCount);[250,750,total*1000+300].forEach(ms=>setTimeout(()=>{let c=getComputedStyle(e.target,'::after');__halo.samples.push({ms,opacity:c.opacity,duration:c.animationDuration,count:c.animationIterationCount,pointer:c.pointerEvents,rect:e.target.getBoundingClientRect().toJSON()})},ms));});
addEventListener('animationiteration',e=>{if(e.animationName==='puc-intro-halo')__halo.iterations.push(e.elapsedTime)});
addEventListener('animationend',e=>{if(e.animationName==='puc-intro-halo')__halo.ends.push(e.elapsedTime)});'''
def run_timing(name,width,height):
 checks=[];reports=[]
 def check(ok,label):
  if not ok:raise AssertionError(name+': '+label)
  checks.append(label)
 cdp('Emulation.setDeviceMetricsOverride',width=width,height=height,deviceScaleFactor=1,mobile=name=='phone')
 hook=cdp('Page.addScriptToEvaluateOnNewDocument',source=RECORDER)['identifier']
 try:
  for page,total in [('',10),('features/',3)]:
   cdp('Emulation.setEmulatedMedia',features=[{'name':'prefers-reduced-motion','value':'no-preference'}])
   goto_url('about:blank');goto_url('https://portare.up.railway.app/'+page);wait_for_load();time.sleep(total+.6)
   data=js('__halo');reports.append({'page':page or 'home','recorded':data})
   check(js('Array.from(document.querySelectorAll("link[rel=stylesheet]")).some(e=>e.href.includes("converter.css?ver=0.1.9"))'),page+': normal page loads 0.1.9')
   check(len(data['starts'])==len(data['ends'])==1 and data['ends']==[total],page+': one animation ends after '+str(total)+' seconds')
   check(len(data['iterations'])==total-1,page+': exact '+str(total)+' one-second pulses')
   check(all(s['duration']=='1s' and s['count']==str(total) and s['pointer']=='none' for s in data['samples']),page+': finite non-intercepting timing')
   check(any(float(s['opacity'])>.1 for s in data['samples'][:-1]),page+': visible initial halo')
   check(data['samples'][-1]['opacity']=='0',page+': fully invisible after completion')
   check(all(s['rect']==data['samples'][0]['rect'] for s in data['samples']),page+': no animation layout shift')
   before=js('__pucInstance.getUnit()');point=js('(()=>{let e=document.querySelector(".puc-floating .puc-control"),r=e.getBoundingClientRect();return [r.x+r.width/2,r.y+r.height/2]})()');click_at_xy(*point);time.sleep(.2)
   check(js('__pucInstance.getUnit()')!=before,page+': physical unit click works')
   js('__pucInstance.refresh()');time.sleep(.2);check(js('__halo.starts.length')==1 and js('getComputedStyle(document.querySelector(".puc-control"),"::after").opacity')=='0',page+': toggle/refresh do not replay')
   check(js('document.documentElement.scrollWidth<=innerWidth+1'),page+': no horizontal overflow')
   # Held frame is for visual inspection only; natural timing was measured above.
   js('document.getAnimations().filter(a=>a.animationName==="puc-intro-halo").forEach(a=>{a.pause();a.currentTime=500;})');time.sleep(.15)
   if not page:print(capture_screenshot())
   cdp('Emulation.setEmulatedMedia',features=[{'name':'prefers-reduced-motion','value':'reduce'}]);goto_url('about:blank');goto_url('https://portare.up.railway.app/'+page);wait_for_load()
   check(js('__halo.starts.length')==0 and js('getComputedStyle(document.querySelector(".puc-control"),"::after").animationName')=='none',page+': reduced motion skips halo')
  check(js('PortareUnitConverter.convertText("34 lbs/cu.ft")')=='544.6 kg/m³','shipped density parser remains correct')
  js('__pucInstance.setUnit("in")');cdp('Emulation.setEmulatedMedia',features=[{'name':'prefers-reduced-motion','value':'no-preference'}])
  result={'checks':checks,'count':len(checks),'reports':reports};(OUT/(name+'.json')).write_text(json.dumps(result,indent=2));print(json.dumps({'viewport':name,'count':len(checks),'checks':checks},indent=2))
 finally:cdp('Page.removeScriptToEvaluateOnNewDocument',identifier=hook)
