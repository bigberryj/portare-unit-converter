'use strict';
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const { JSDOM } = require('jsdom');
const { convertText, init } = require('../assets/converter.js');
const actual = JSON.parse(fs.readFileSync(path.join(__dirname, '../evidence/blankets-0.1.5/before.json'), 'utf8'));
const options = { remember: false, defaultUnit: 'in', decimals: 1 };
function expected(source) {
  return source.replace(/(\d+(?:\.\d+)?)["″”]/g, (_, n) => String(Number((Number(n) * 2.54).toFixed(1))) + ' cm').replace(/cm[x×]\s*/g, 'cm x ');
}
for (const { source } of actual) test('blanket catalog: ' + source, () => assert.equal(convertText(source), expected(source)));
for (const [source, target] of [
  ['24” square cocktail table blankets', '61 cm square cocktail table blankets'],
  ['24" SQUARE cocktail table', '61 cm SQUARE cocktail table'],
  ['24″ sq. cocktail table', '61 cm sq. cocktail table'],
  ['24 inches square cocktail table', '61 cm square cocktail table'],
  ['24″ square', '61 cm square'],
  ['Dining 60″ Round (seats 6)', 'Dining 152.4 cm Round (seats 6)'],
  ['30”x72” Portare dining table', '76.2 cm x 182.9 cm Portare dining table'],
  ['48”×96” Kings dining table', '121.9 cm × 243.8 cm Kings dining table']
]) test('shape/catalog qualifier: ' + source, () => assert.equal(convertText(source), target));
for (const source of [
 '24″ square inches', '24″ square inches of table material', '24″ square feet of table coverings',
 '24” sq. in. table material', '24 inches square', '24 inches cubed', '24″ cubic table volume',
 '24 square inches', '24 inches squared', '24″ (square inches)', '24″²', '2 in square brackets', 'He said 24" hello',
 '“24” square cocktail table', '6′ 2″ round table', 'SKU24in', 'Modelx24" table'
]) test('do not linear-convert area/prose/model: ' + source, () => assert.equal(convertText(source), source));
test('whole blanket list and dynamic options restore exact original markup, links and submitted values', async t => {
 const rows=actual.map(({source})=>'<li><a href="/blankets/">'+source+'</a></li>').join('');
 const dom=new JSDOM('<!doctype html><body><ul id="blankets">'+rows+'</ul><form><select name="blanket"><option selected>24” square cocktail table</option></select></form>',{url:'https://portare.example/'});
 const {window:win}=dom,doc=win.document,instance=init(win,options);t.after(()=>{instance.destroy();win.close();});
 const original=doc.querySelector('#blankets').innerHTML;
 for(let i=0;i<5;i++){
  instance.setUnit('cm');
  [...doc.querySelectorAll('#blankets a')].forEach((a,i)=>{assert.equal(a.textContent,expected(actual[i].source));assert.equal(a.getAttribute('href'),'/blankets/');});
  assert.equal(new win.FormData(doc.querySelector('form')).get('blanket'),'24” square cocktail table');
  instance.setUnit('in');assert.equal(doc.querySelector('#blankets').innerHTML,original);
 }
 instance.setUnit('cm');
 const option=doc.createElement('option');option.value='blanket-42-square';option.textContent='42” square cocktail table';doc.querySelector('select').append(option);
 await new Promise(r=>win.setTimeout(r,20));assert.equal(option.textContent,'106.7 cm square cocktail table');assert.equal(option.value,'blanket-42-square');
 instance.setUnit('in');assert.equal(option.textContent,'42” square cocktail table');
});
