import fs from 'node:fs/promises';
import path from 'node:path';
import {Workbook,SpreadsheetFile} from '@oai/artifact-tool';
const root=process.argv[2];const previewDir=process.argv[3];const d=JSON.parse(await fs.readFile(path.join(root,'data/dashboard_data.json'),'utf8'));
const wb=Workbook.create({defaultFont:'Calibri'});
const names=['Dashboard','Components','Products','BOM','Assessments','Documents','Actions','Regulatory Limits','Materials','Suppliers'];
const sh=Object.fromEntries(names.map(n=>[n,wb.worksheets.add(n)]));
const navy='#233B50',blue='#336B87',light='#E9F0F5',body='#182D40';
const asof=(new Date('2026-12-01T00:00:00Z').getTime()/86400000)+25569;
const date=v=>v?(new Date(v+'T00:00:00Z').getTime()/86400000)+25569:null;
const number=v=>v===''||v==null?null:Number(v);
let col=n=>{let s='';while(n>0){let r=(n-1)%26;s=String.fromCharCode(65+r)+s;n=Math.floor((n-1)/26)}return s};
function setup(n,title,headers,rows,widths){
 const s=sh[n];s.showGridLines=false;s.getRange('A:A').format.columnWidth=2.83;
 s.getRange('B2').values=[[title]];s.getRange('B2').format.font={name:'Calibri',size:14,bold:true,color:navy};
 s.getRange('B3').values=[[n]];s.getRange('B3').format.font={color:'#607486',size:10,italic:true};
 s.getRange('B2:'+col(headers.length+1)+'2').format.borders={bottom:{style:'thin',color:blue}};
 s.getRangeByIndexes(4,1,1,headers.length).values=[headers];
 let area=s.getRangeByIndexes(5,1,rows.length,headers.length);
 area.values=rows;area.format.font={name:'Calibri',size:10,color:body};area.format.rowHeight=15;area.format.verticalAlignment='center';
 let h=s.getRangeByIndexes(4,1,1,headers.length);h.format.fill=navy;h.format.font={name:'Calibri',size:10,bold:true,color:'#FFFFFF'};h.format.wrapText=true;h.format.rowHeight=30;h.format.horizontalAlignment='center';h.format.verticalAlignment='center';
 for(let i=0;i<headers.length;i++)s.getRange(col(i+2)+':'+col(i+2)).format.columnWidth=widths[i]||19;
 const t=s.tables.add(s.getRangeByIndexes(4,1,rows.length+1,headers.length),true,'t'+n.replace(/[^a-z]/gi,''));t.style='TableStyleMedium2';t.showFilterButton=true;t.showBandedRows=true;
 s.freezePanes.freezeRows(5);
 return s;
}
function formulas(s,c,arr){s.getRange(c+'6:'+c+(arr.length+5)).formulas=arr.map(x=>[x]);}
function checkstyle(s,letter,last){for(const [label,color] of [['Potential Non-Compliance','#FBE6E5'],['Exemption Review Required','#EDE4F5'],['Insufficient Evidence','#FFF0D6'],['Pass Screening','#DCF4E8'],['Review Required','#FBE6E5'],['Ready','#DCF4E8'],['Critical','#FBE6E5'],['High','#FFF0D6'],['Overdue','#FBE6E5'],['Missing','#FBE6E5'],['Pending Verification','#EDE4F5']]){s.getRange(letter+'6:'+letter+last).conditionalFormats.addCustom('='+letter+'6="'+label+'"',{fill:color});}}
const reg=setup('Regulatory Limits','EU RoHS Annex II screening limits',['Substance','Limit (% w/w)','Limit (ppm)','Official reference'],d.regulatory.map(x=>[x.substance_name,number(x.regulatory_limit_percent),number(x.limit_ppm),x.source]),[44,18,16,78]);reg.getRange('C6:C15').setNumberFormat('0.00');
const a=setup('Assessments','Material-substance screening',['Assessment ID','Material ID','Component ID','Substance','Concentration (% w/w)','Limit (% w/w)','Evidence type','Evidence reference','Exemption claim','Screening status','Record origin'],d.assessments.map(x=>[x.assessment_id,x.material_id,x.component_id,x.substance_name,number(x.concentration_percent),null,x.evidence_type,x.evidence_reference||null,x.exemption_status,null,x.record_origin]),[18,16,16,45,20,17,30,20,27,29,38]);
const an=d.assessments.length+5;formulas(a,'G',d.assessments.map((x,i)=>`=IFERROR(VLOOKUP(E${i+6},'Regulatory Limits'!$B$6:$C$15,2,FALSE),"")`));formulas(a,'K',d.assessments.map((x,i)=>{let r=i+6;return `=IF(OR(G${r}="",F${r}="",F${r}<0,F${r}>100),"Insufficient Evidence",IF(F${r}>G${r},IF(J${r}="None","Potential Non-Compliance","Exemption Review Required"),IF(OR(I${r}="",H${r}="None on File",H${r}=""),"Insufficient Evidence","Pass Screening")))`;}));
a.getRange('F6:G'+an).setNumberFormat('0.00000');a.getRange('F6:F'+an).format.fill='#FFF4D2';a.dataValidations.add({range:'F6:F'+an,rule:{type:'decimal',operator:'between',formula1:0,formula2:100}});checkstyle(a,'K',an);
const docs=setup('Documents','Supplier compliance documentation',['Document ID','Component ID','Document type','Issue date','Review date','Verification','Readiness'],d.documents.map(x=>[x.document_id,x.component_id,x.document_type,date(x.issue_date),date(x.review_date),x.verification_status,null]),[17,16,35,16,16,25,25]);const dn=d.documents.length+5;
formulas(docs,'H',d.documents.map((x,i)=>{let r=i+6;return `=IF(OR(E${r}="",F${r}=""),"Missing",IF(F${r}<Dashboard!$D$3,"Review Overdue",IF(G${r}="Verified","Ready","Pending Verification")))`}));
docs.getRange('E6:F'+dn).setNumberFormat('yyyy-mm-dd');checkstyle(docs,'H',dn);
const act=setup('Actions','Corrective action tracker',['Action ID','Component ID','Issue','Severity','Owner','Assigned','Target date','Actual closure','Action status'],d.actions.map(x=>[x.action_id,x.component_id,x.compliance_issue,x.severity,x.responsible_department,date(x.assigned_date),date(x.target_closure_date),date(x.actual_closure_date),null]),[16,16,66,15,25,16,16,16,19]);const acn=d.actions.length+5;formulas(act,'J',d.actions.map((x,i)=>{let r=i+6;return `=IF(AND(I${r}<>"",I${r}<=Dashboard!$D$3),"Closed",IF(H${r}<Dashboard!$D$3,"Overdue","Open"))`;}));act.getRange('G6:I'+acn).setNumberFormat('yyyy-mm-dd');checkstyle(act,'J',acn);
const comp=setup('Components','Component status and review queue',['Component ID','Component name','Category','Supplier ID','Country','Criticality','Products used in','Screening status','Document gaps','Open actions','Overdue actions','Review readiness','Risk priority'],d.components.map(x=>[x.component_id,x.component_name,x.component_category,x.supplier_id,x.country,x.component_criticality,null,null,null,null,null,null,null]),[17,34,24,15,16,16,16,30,15,15,15,30,17]);const cn=d.components.length+5;
const b=setup('BOM','Product bill of materials',['Product ID','Component ID','Quantity','Screening status','Review readiness'],d.bom.map(x=>[x.product_id,x.component_id,number(x.quantity),null,null]),[17,17,13,30,30]);const bn=d.bom.length+5;
formulas(b,'E',d.bom.map((x,i)=>`=VLOOKUP(C${i+6},Components!$B$6:$N$${cn},8,FALSE)`));formulas(b,'F',d.bom.map((x,i)=>`=VLOOKUP(C${i+6},Components!$B$6:$N$${cn},12,FALSE)`));
const A=(r,status)=>`COUNTIFS(Assessments!$D$6:$D$${an},B${r},Assessments!$K$6:$K$${an},"${status}")`;
for(const [letter,fn] of Object.entries({
 H:r=>`=COUNTIF(BOM!$C$6:$C$${bn},B${r})`,
 I:r=>`=IF(${A(r,'Potential Non-Compliance')}>0,"Potential Non-Compliance",IF(${A(r,'Exemption Review Required')}>0,"Exemption Review Required",IF(OR(${A(r,'Insufficient Evidence')}>0,COUNTIF(Assessments!$D$6:$D$${an},B${r})<>20),"Insufficient Evidence","Pass Screening")))`,
 J:r=>`=COUNTIFS(Documents!$C$6:$C$${dn},B${r},Documents!$H$6:$H$${dn},"<>Ready")`,
 K:r=>`=COUNTIFS(Actions!$C$6:$C$${acn},B${r},Actions!$J$6:$J$${acn},"<>Closed")`,
 L:r=>`=COUNTIFS(Actions!$C$6:$C$${acn},B${r},Actions!$J$6:$J$${acn},"Overdue")`,
 M:r=>`=IF(OR(I${r}<>"Pass Screening",J${r}>0,K${r}>0),"Review Required","Screening & Records Ready")`,
 N:r=>`=IF(AND(I${r}="Potential Non-Compliance",OR(G${r}="High",H${r}>=3)),"Critical",IF(OR(I${r}="Potential Non-Compliance",I${r}="Exemption Review Required",L${r}>0,AND(I${r}="Insufficient Evidence",G${r}="High")),"High",IF(OR(I${r}="Insufficient Evidence",J${r}>0,K${r}>0),"Medium","Low")))`
}))formulas(comp,letter,d.components.map((x,i)=>fn(i+6)));
checkstyle(comp,'I',cn);checkstyle(comp,'M',cn);checkstyle(comp,'N',cn);
const p=setup('Products','Product BOM exposure',['Product ID','Product name','Category','Market','BOM components','Flagged screening components','Components requiring review'],d.products.map(x=>[x.product_id,x.product_name,x.product_category,x.target_market,null,null,null]),[17,34,26,18,18,25,25]);const pn=d.products.length+5;
formulas(p,'F',d.products.map((x,i)=>`=COUNTIF(BOM!$B$6:$B$${bn},B${i+6})`));formulas(p,'G',d.products.map((x,i)=>`=COUNTIFS(BOM!$B$6:$B$${bn},B${i+6},BOM!$E$6:$E$${bn},"<>Pass Screening")`));formulas(p,'H',d.products.map((x,i)=>`=COUNTIFS(BOM!$B$6:$B$${bn},B${i+6},BOM!$F$6:$F$${bn},"Review Required")`));
setup('Materials','Homogeneous material master',['Material ID','Component ID','Material name','Material type'],d.materials.map(x=>[x.material_id,x.component_id,x.material_name,x.material_type]),[17,17,36,25]);
setup('Suppliers','Supplier master',['Supplier ID','Supplier name','Country','Category','Criticality'],d.suppliers.map(x=>[x.supplier_id,x.supplier_name,x.country,x.supplier_category,x.supplier_criticality]),[17,43,18,32,18]);
const dash=sh.Dashboard;dash.showGridLines=false;dash.getRange('A:A').format.columnWidth=2.83;dash.getRange('B:B').format.columnWidth=34;dash.getRange('C:C').format.columnWidth=21;dash.getRange('D:D').format.columnWidth=19;dash.getRange('E:H').format.columnWidth=15;
dash.getRange('B2').values=[['Hardware compliance monitoring']];dash.getRange('B2').format.font={name:'Calibri',size:14,color:navy,bold:true};dash.getRange('B2:H2').format.borders={bottom:{style:'thin',color:blue}};dash.getRange('B3').values=[['Dashboard']];dash.getRange('C3').values=[['As-of date']];dash.getRange('D3').values=[[asof]];dash.getRange('D3').setNumberFormat('yyyy-mm-dd');dash.getRange('D3').format.fill='#FFF4D2';dash.getRange('B5:C5').values=[['Screening status','Components']];dash.getRange('B6:B9').values=[['Pass Screening'],['Insufficient Evidence'],['Potential Non-Compliance'],['Exemption Review Required']];for(let i=6;i<=9;i++)dash.getRange('C'+i).formulas=[[`=COUNTIF(Components!$I$6:$I$${cn},B${i})`]];
dash.getRange('B10:C10').values=[['Total components',null]];dash.getRange('C10').formulas=[['=SUM(C6:C9)']];
dash.getRange('B12:C12').values=[['Readiness & actions','Count']];let metrics=[['Components requiring review',`=COUNTIF(Components!$M$6:$M$${cn},"Review Required")`],['Products with review-required parts',`=COUNTIF(Products!$H$6:$H$${pn},">0")`],['Verified and current documents',`=COUNTIF(Documents!$H$6:$H$${dn},"Ready")`],['Required documents',`=COUNTA(Documents!$B$6:$B$${dn})`],['Document readiness rate','=IFERROR(C15/C16,"n.a.")'],['Overdue actions',`=COUNTIF(Actions!$J$6:$J$${acn},"Overdue")`],['Closed actions',`=COUNTIF(Actions!$J$6:$J$${acn},"Closed")`],['Total actions',`=COUNTA(Actions!$B$6:$B$${acn})`],['Action closure rate','=IFERROR(C19/C20,"n.a.")']];
metrics.forEach(([label,f],i)=>{dash.getRange('B'+(13+i)).values=[[label]];dash.getRange('C'+(13+i)).formulas=[[f]]});dash.getRange('C17').setNumberFormat('0.0%');dash.getRange('C21').setNumberFormat('0.0%');dash.getRange('B5:C21').format.font={name:'Calibri',size:10,color:body};dash.getRange('B5:C21').format.rowHeight=16;for(let r of [5,12]){dash.getRange('B'+r+':C'+r).format.fill=navy;dash.getRange('B'+r+':C'+r).format.font={color:'#FFFFFF',bold:true,size:10,name:'Calibri'}}dash.getRange('B10:C10').format.fill=light;dash.getRange('B10:C10').format.font.bold=true;
dash.getRange('B23:H25').merge();dash.getRange('B23').values=[['Simulated dataset. Concentrations are numerical percentage points by homogeneous-material weight (0.1 = 0.1%). Screening and document readiness are internal triage, not certification. Edit concentrations on Assessments; use the dashboard to confirm status changes. Fixed snapshot: 1 Dec 2026.']];dash.getRange('B23:H25').format.wrapText=true;dash.getRange('B23:H25').format.font={name:'Calibri',size:10,color:'#607486'};dash.getRange('B23:H25').format.rowHeight=20;
const chart=dash.charts.add('bar',dash.getRange('B5:C9'));chart.title='Substance-screening status';chart.titleTextStyle.fontSize=12;chart.hasLegend=false;chart.setPosition('E5','I19');chart.series.items[0].fill='#336B87';
wb.calculationSettings={...wb.calculationSettings,mode:'autoNoTable',iterate:true,iterateCount:100,iterateDelta:0.001};
console.log('Recalculating...');wb.recalculate();
console.log((await wb.inspect({kind:'table',range:'Dashboard!B5:C21',include:'values,formulas',tableMaxRows:18,tableMaxCols:2})).ndjson);
console.log('Export...');const output=await SpreadsheetFile.exportXlsx(wb);await output.save(path.join(root,'excel/Hardware_Compliance_Analytics.xlsx'));
await fs.mkdir(previewDir,{recursive:true});for(const n of names){try{let range=n==='Dashboard'?'A1:I25':'A1:H11';let blob=await wb.render({sheetName:n,range,scale:1,format:'png'});await fs.writeFile(path.join(previewDir,n+'.png'),new Uint8Array(await blob.arrayBuffer()));}catch(e){console.log('Preview error',n,String(e))}}
console.log('Done');
