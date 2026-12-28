(function(root,factory){ const core=factory(); if(typeof module==="object")module.exports=core;else root.TideCore=core; })(typeof window!=="undefined"?window:globalThis,function(){
 "use strict";
 const blank=()=>({lang:"zh",saved:[],completed:{},best:{}});
 function normalize(s,courses){ const b=blank(); if(!s||typeof s!=="object")return b; b.lang=s.lang==="en"?"en":"zh"; const ids=new Set(courses.map(c=>c.id)); b.saved=[...new Set(Array.isArray(s.saved)?s.saved.filter(id=>ids.has(id)):[])]; for(const c of courses){const a=s.completed?.[c.id]; if(Array.isArray(a))b.completed[c.id]=[...new Set(a.filter(x=>c.lessons.some(l=>l.id===x)))]; const best=s.best?.[c.id];if(Number.isInteger(best)&&best>=0&&best<=5)b.best[c.id]=best;}return b; }
 const done=(s,c)=>s.completed[c.id]?.length||0, best=(s,c)=>s.best[c.id]??null;
 const certified=(s,c)=>done(s,c)===4&&(best(s,c)??0)>=4;
 function mark(s,c,id){ if(!c.lessons.some(l=>l.id===id))return false; const a=s.completed[c.id]??(s.completed[c.id]=[]); if(a.includes(id))return false;a.push(id);return true; }
 function toggleSaved(s,c){const i=s.saved.indexOf(c.id);if(i>=0)s.saved.splice(i,1);else s.saved.push(c.id);return i<0;}
 function resume(s,c){return c.lessons.find(l=>!(s.completed[c.id]||[]).includes(l.id))||c.lessons[0];}
 function grade(c,answers){ if(!Array.isArray(answers)||answers.length!==c.quiz.length||answers.some((a,i)=>!Number.isInteger(a)||a<0||a>=c.quiz[i].options.length))return null;return answers.reduce((score,a,i)=>score+(c.quiz[i].options[a].correct?1:0),0);}
 function submit(s,c,answers){let score=grade(c,answers);if(score===null)return null;s.best[c.id]=Math.max(s.best[c.id]??0,score);return score;}
 function summary(s,all){return {done:all.reduce((n,c)=>n+done(s,c),0),total:all.reduce((n,c)=>n+c.lessons.length,0),certs:all.filter(c=>certified(s,c)).length,saved:s.saved.length};}
 function filter(s,all,{q="",cat="",progress="",mode="explore"}={}){q=q.trim().toLowerCase();return all.filter(c=>{const hits=[...Object.values(c.title),...Object.values(c.description)].join(" ").toLowerCase().includes(q);const n=done(s,c);return hits&&(!cat||c.category===cat)&&(!progress||(progress==="new"&&n===0)||(progress==="active"&&n>0&&!certified(s,c))||(progress==="certified"&&certified(s,c)))&&(mode!=="saved"||s.saved.includes(c.id))&&(mode!=="learning"||n>0||best(s,c)!==null);});}
 return {blank,normalize,done,best,certified,mark,toggleSaved,resume,grade,submit,summary,filter};
});
