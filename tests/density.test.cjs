'use strict';
const test=require('node:test'),assert=require('node:assert/strict');
const {JSDOM}=require('jsdom');const {convertText,init}=require('../assets/converter.js');
for(const source of ['34 lbs/cu.ft','34 lb/cu. ft.','34 lbs/cu ft','34 lbs/ft³','34 lb/ft^3','34 pounds per cubic foot','34 lb / cubic feet','34 LB/CU.FT','34 lb/ft3'])test('density syntax: '+source,()=>assert.equal(convertText(source),'544.6 kg/m³'));
for(const source of ['34 lb/ft²','34 lb/ft','34 lb/cu.in','34 lb/cu.ft2','34 lb/cu.ft³','34 lb/cu.ft/s','34 lb/cu.ft-force','34 lb/ft3x','SKU34 lbs/cu.ft','-34 lbs/cu.ft','£34 lbs/cu.ft','1/0 lbs/cu.ft','1000001 lbs/cu.ft','https://example.com/34lbs/cu.ft','544.6 kg/m³'])test('unsupported density stays untouched: '+source,()=>assert.equal(convertText(source),source));
const actual=require('../evidence/density-0.1.7/before.json');
for(const source of actual)test('published Features label: '+source,()=>{
 const density=Number(source.match(/^\d+/)[0]);
 const target=source.replace(/^\d+ lbs\/cu\.ft(?:\.(?!\w))?/,String(Number((density*0.45359237/0.3048**3).toFixed(1)))+' kg/m³');
 // The remaining mass and length units must convert together too.
 assert.equal(convertText(source),convertText(target));
 assert.notEqual(convertText(source),source);
});
test('density precision and combined units',()=>{assert.equal(convertText('34 lbs/cu.ft',0),'545 kg/m³');assert.equal(convertText('34 lbs/cu.ft',3),'544.628 kg/m³');assert.equal(convertText('72 inches; 100 lb; 34 lbs/cu.ft'),'182.9 cm; 45.4 kg; 544.6 kg/m³');assert.equal(convertText('30–34 lbs/cu.ft'),'480.6–544.6 kg/m³');});
test('density reverses exactly and preserves submitted option values including dynamic insertions',async t=>{
 const source='Density: 34 lbs/cu.ft';const dom=new JSDOM('<body><p>'+source+'</p><form><select name="density"><option>34 lbs/cu.ft</option></select><input name="raw" value="34 lbs/cu.ft"></form><code>34 lbs/cu.ft</code>',{url:'https://portare.example/'});
 const w=dom.window,d=w.document,a=init(w,{remember:false});t.after(()=>{a.destroy();w.close();});
 for(let i=0;i<3;i++){a.setUnit('cm');assert.equal(d.querySelector('p').textContent,'Density: 544.6 kg/m³');assert.equal(d.querySelector('option').textContent,'544.6 kg/m³');assert.deepEqual([...new w.FormData(d.querySelector('form'))],[['density','34 lbs/cu.ft'],['raw','34 lbs/cu.ft']]);assert.equal(d.querySelector('code').textContent,'34 lbs/cu.ft');a.setUnit('in');assert.equal(d.querySelector('p').textContent,source);}
 a.setUnit('cm');const p=d.createElement('p');p.textContent=source;d.body.append(p);await new Promise(r=>w.setTimeout(r,30));assert.equal(p.textContent,'Density: 544.6 kg/m³');a.setUnit('in');assert.equal(p.textContent,source);
});
