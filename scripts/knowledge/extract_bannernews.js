const vm=require('vm'),fs=require('fs');
const [,,file,out]=process.argv;
const stub=new Proxy(function(){},{get:(t,k)=>k===Symbol.toPrimitive?()=>'':stub,apply:()=>stub,construct:()=>stub,set:()=>true});
const ctx={document:stub,window:stub,$:stub,jQuery:stub,URL:function(){return {searchParams:{get:()=>''}}},location:stub,console};
vm.createContext(ctx);
let src=fs.readFileSync(file,'utf8').replace(/^\s*(let|const)\s/mg,'var ');
try{vm.runInContext(src,ctx,{timeout:5000})}catch(e){console.error('warn',file,e.message)}
const res={};for(const k of Object.keys(ctx)){if(['document','window','$','jQuery','URL','location','console'].includes(k))continue;const v=ctx[k];if(Array.isArray(v)||(v&&typeof v==='object'))try{JSON.stringify(v);res[k]=v}catch(e){}}
fs.writeFileSync(out,JSON.stringify(res));console.log(file,Object.keys(res).map(k=>k+':'+(Array.isArray(res[k])?res[k].length:'obj')).join(' '));
