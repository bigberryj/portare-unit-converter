'use strict';
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const {JSDOM}=require('jsdom');const {convertText,init}=require('../assets/converter.js');
const actual=JSON.parse(fs.readFileSync(path.join(__dirname,'../evidence/weights-0.1.6/before.json'),'utf8'));
const kg=(n,d=1)=>String(Number((n*0.45359237).toFixed(d)))+' kg';
for(const source of actual)test('real weight: '+source,()=>assert.equal(convertText(source),kg(Number(source.replace(/lbs?\.?/i,'')))));
for(const [source,target] of [
 ['100 lb','45.4 kg'],['100lbs','45.4 kg'],['100 LBS','45.4 kg'],['100 lbs.','45.4 kg.'],
 ['1 pound','0.5 kg'],['2 pounds','0.9 kg'],['Weight:67lb','Weight:30.4 kg'],
 ['2.5 lb','1.1 kg'],['½ lb','0.2 kg'],['1 1/2 pounds','0.7 kg'],
 ['1,200 lbs','544.3 kg'],['1,200.5 lb','544.5 kg'],['10–20 lb','4.5–9.1 kg'],
 ['10lb–20lb','4.5 kg–9.1 kg'],['10, 20 and 30 lbs','4.5, 9.1 and 13.6 kg'],
 ['2 x 30 lb','2 x 13.6 kg'],['20-lb table','9.1 kg table'],
 ['24” square cocktail table, 67lb','61 cm square cocktail table, 30.4 kg']
])test('mass syntax: '+source,()=>assert.equal(convertText(source),target));
for(const source of ['74ln','45 kg','67 kilograms','Model-67lb','SKU67lbs','/files/67lb','https://example.com/67lb','67lb.csv','67lbf','67lb-ft','67lb/ft²','67 pounds per square foot','67 lb force','5 lb 8 oz','8 oz 5 lb','£20 pounds','£ 20 pounds','Costs 20 pounds','20 pounds sterling','20-pound-note','-24lb','1,20lb','1/0 lb','2 poundsign','1000001 lb'])test('preserve unsupported mass: '+source,()=>assert.equal(convertText(source),source));
test('weight precision uses the same bounded setting as length',()=>{assert.equal(convertText('1 lb',6),'0.453592 kg');assert.equal(convertText('100 lb',0),'45 kg');assert.equal(convertText('1 lb',2),'0.45 kg');});
test('mixed dimensions/weights, dynamic text, exact reversal and original FormData',async t=>{
 const source='72 inches, 100lbs';const dom=new JSDOM('<body><p>'+source+'</p><a href="/100lb">100lbs</a><form><input name="weight" value="100lbs"><select name="size"><option>100lbs</option></select></form>',{url:'https://portare.example/'});
 const win=dom.window,doc=win.document,instance=init(win,{remember:false});t.after(()=>{instance.destroy();win.close();});const before=doc.querySelector('p').innerHTML;
 for(let i=0;i<5;i++){instance.setUnit('cm');assert.equal(doc.querySelector('p').textContent,'182.9 cm, 45.4 kg');assert.deepEqual([...new win.FormData(doc.querySelector('form'))],[['weight','100lbs'],['size','100lbs']]);instance.setUnit('in');assert.equal(doc.querySelector('p').innerHTML,before);}
 instance.setUnit('cm');const p=doc.createElement('p');p.textContent='67lb';doc.body.append(p);await new Promise(r=>win.setTimeout(r,20));assert.equal(p.textContent,'30.4 kg');assert.equal(doc.querySelector('a').getAttribute('href'),'/100lb');instance.setUnit('in');assert.equal(p.textContent,'67lb');
});
