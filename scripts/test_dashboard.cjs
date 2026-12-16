/* Offline smoke-test: executes dashboard JS against a minimal DOM stub.
   This validates filter and rendering logic, not graphical browser behavior. */
const fs=require('fs'),vm=require('vm'),path=require('path'),assert=require('assert');
const root=path.join(__dirname,'..');
const page=fs.readFileSync(path.join(root,'assets','Hardware_Compliance_Dashboard.html'),'utf8');
const js=page.match(/<script>([\s\S]*)<\/script>/)[1];
const nodes={};function el(id){return nodes[id]??=( {id,innerHTML:'',textContent:'',classList:{add(){},remove(){},toggle(){}},focus(){},setSelectionRange(){}} )}
const document={querySelector:el,getElementById:s=>el('#'+s),querySelectorAll:()=>[],addEventListener(){},createElement:()=>({click(){}})};
const ctx=vm.createContext({document,console,Blob,URL,Set,Object,Math,Date});vm.runInContext(js,ctx);
function run(code){return vm.runInContext(code,ctx)}
assert.strictEqual(run('filtered().c.length'),150);
assert.strictEqual(run('filtered().a.length'),3000);
assert.match(el('#kpis').innerHTML,/<strong>134<\/strong>/);
run("state.supplier='SUP-001';render()");
assert(run('filtered().c.length')<150);
run("state.supplier='';state.product='PRD-01';render()");
assert.strictEqual(run('filtered().c.length'),run("D.bom.filter(x=>x.product_id==='PRD-01').length"));
run("state.product='';state.tab='materials';state.substance='Cadmium (Cd)';render()");
assert.strictEqual(run('filtered().a.length'),300);
assert.match(el('#kpis').innerHTML,/<strong>300<\/strong>/);
run("state.substance='';state.tab='actions';render()");
assert.match(el('#kpis').innerHTML,/<strong>220<\/strong>/);
assert.match(el('#kpis').innerHTML,/<strong>21.1%<\/strong>/);
run("state.search='CAPA-0001';render()");assert.strictEqual(run('rowsForExport.length'),1);
run("openDetail('CMP-0001')");assert.match(el('#detailbody').innerHTML,/Material assessments/);
console.log('Dashboard JavaScript: baseline KPIs, supplier/product/substance filters, search, detail generation passed.');
