'use strict';
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs');
const css=fs.readFileSync(require('node:path').join(__dirname,'../assets/converter.css'),'utf8');
test('page halo is finite and scoped to a decorative, non-intercepting pseudo-element',()=>{
 assert.match(css,/@media\s*\(prefers-reduced-motion:\s*no-preference\)/);
 assert.match(css,/body\.home\s+\.puc-control::after\s*\{\s*animation-iteration-count:\s*10/);
 const rule=css.match(/body:not\(\.wp-admin\)\s+\.puc-control::after\s*\{([^}]+)\}/)[1];
 assert.match(rule,/pointer-events:\s*none/);assert.match(rule,/position:\s*absolute/);
 assert.match(rule,/animation:\s*puc-intro-halo\s+1s\s+ease-in-out\s+3\s+both/);
 assert.match(rule,/opacity:\s*0/);assert.doesNotMatch(rule,/infinite|transform|padding|margin/);
 assert.match(css,/@keyframes puc-intro-halo/);assert.match(css,/100%\s*\{\s*opacity:\s*0/);
});
