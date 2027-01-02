// Convertit la banque (questions.json + dessins de bank.html) en un fichier intermédiaire.
// Usage : node tool/fr/importer_banque.mjs <questions.json> <bank.html> <sortie.json>
import fs from 'node:fs';
const [,,qf,hf,sortie]=process.argv, Q=JSON.parse(fs.readFileSync(qf)), h=fs.readFileSync(hf,'utf8');
const js=h.slice(h.indexOf('const box='),h.indexOf("const m=document"));
const {F,syn}=new Function(js+';return {F,syn}')();
const attrs=(tag,a)=>{
  const o={}; for(const m of a.matchAll(/([\w:-]+)="([^"]*)"/g)) o[m[1]]=m[2];
  const c=o.class; delete o.class; const st=o.style; delete o.style;
  if(tag=='text') Object.assign(o,{fill:'currentColor','font-size':'15'});
  else Object.assign(o,{stroke:c=='g'?'#9a9a9a':c=='c'?'#2f7fe0':'currentColor',fill:'none','stroke-width':c=='g'?'1':c=='c'?'3':'2'});
  if(st) for(const d of st.split(';')){const [k,v]=d.split(':'); if(v) o[k.trim()]=v.trim()}
  return Object.entries(o).map(([k,v])=>` ${k}="${v}"`).join('');
};
const conv=s=>{
  const alt=s.match(/aria-label="([^"]*)"/)[1], vb=s.match(/viewBox="([^"]*)"/)[1];
  const corps=s.replace(/^<svg[^>]*>/,'').replace(/<\/svg>$/,'').replace(/<(path|rect|line|circle|text)\b([^>]*?)(\/?)>/g,(_,t,a,e)=>`<${t}${attrs(t,a)}${e}>`);
  return {svg:`<svg xmlns="http://www.w3.org/2000/svg" viewBox="${vb}">${corps}</svg>`,description:alt};
};
const out=Q.map(q=>({id:q.id,famille:q.famille,epreuve:q.epreuve,titreFamille:q.titre_famille,enonce:q.enonce,reponses:['A','B','C','D'].map(k=>q.reponses[k]),bonne:'ABCD'.indexOf(q.bonne),explication:q.explication,source:q.source,...(q.piege?{piege:q.piege}:{}),...(q.figure?{figure:conv(typeof q.figure=='string'?F[q.figure]:q.figure.svg||syn(q.figure))}:{})}));
if(out.some(q=>/undefined/.test(JSON.stringify(q)))) throw Error('champ manquant');
fs.writeFileSync(sortie,JSON.stringify(out));
console.log(out.length,'questions,',out.filter(q=>q.figure).length,'figures');
