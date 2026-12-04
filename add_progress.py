from pathlib import Path
import re
base=Path('/mnt/data/tlp_work')
css='''
/* Persistent study progress */
.progress-panel{margin:18px 0 28px;padding:18px 20px;background:#e8eee7;border:1px solid #d1ddd2;border-radius:18px;color:var(--ink)}
.progress-panel-top{display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap}
.progress-panel h2{font-size:16px;margin:0 0 4px}.progress-panel p{font-size:11px;color:var(--muted);margin:0}
.progress-total{font-size:22px;font-weight:900;color:var(--field)}
.progress-track{height:9px;background:#d4ddd5;border-radius:99px;overflow:hidden;margin:12px 0 8px}
.progress-fill{height:100%;width:0;background:var(--field2);border-radius:99px;transition:width .2s}
.progress-meta{display:flex;justify-content:space-between;gap:12px;font-size:10px;color:var(--muted)}
.progress-reset{border:1px solid #c5d0c6;background:#fffdf7;border-radius:9px;padding:7px 10px;font-size:10px;font-weight:750;color:var(--ink)}
.unit-item{display:flex!important;align-items:center;gap:10px;}
.unit-item .unit-number{flex:0 0 auto}
.unit-item .unit-title{flex:1;min-width:0}
.unit-done{display:inline-flex;align-items:center;gap:6px;flex:0 0 auto;font-size:9px;font-weight:750;color:var(--field);cursor:pointer;white-space:nowrap}
.unit-done input{width:16px;height:16px;accent-color:var(--field);cursor:pointer}
.unit-item.is-complete .unit-title{text-decoration:line-through;text-decoration-color:#91aaa0;color:#788984}
.unit-item.is-complete{background:rgba(138,200,180,.10)}
.home-progress{margin:0 0 22px;padding:18px 20px;background:#e8eee7;border:1px solid #d1ddd2;border-radius:18px}
.home-progress h2{font-size:17px;margin:0 0 5px}.home-progress p{font-size:11px;color:var(--muted);margin:0}
.home-progress-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin-top:14px}
.home-progress-item{background:#fffdf7;border:1px solid var(--line);border-radius:12px;padding:12px}
.home-progress-item b{display:block;font-size:16px}.home-progress-item small{font-size:9px;color:var(--muted);letter-spacing:.08em;text-transform:uppercase}
@media(max-width:650px){.home-progress-grid{grid-template-columns:1fr}.unit-done{font-size:8px}.unit-item{gap:6px}}
'''
script='''
<script>
(()=>{
 const KEY='the-learning-pitch-progress-v1';
 const phases={foundations:{label:'Foundations',start:1,end:33},intermediate:{label:'Intermediate',start:34,end:95},consolidation:{label:'Consolidation',start:96,end:145}};
 const phaseKey=location.pathname.includes('course-foundations')?'foundations':location.pathname.includes('course-intermediate')?'intermediate':location.pathname.includes('course-consolidation')?'consolidation':null;
 const read=()=>{try{const v=JSON.parse(localStorage.getItem(KEY)||'[]');return new Set(Array.isArray(v)?v.filter(n=>Number.isInteger(n)&&n>=1&&n<=145):[])}catch(e){return new Set()}};
 const save=set=>{try{localStorage.setItem(KEY,JSON.stringify([...set].sort((a,b)=>a-b)));return true}catch(e){return false}};
 let done=read();
 const count=(a,b)=>{let n=0;for(let i=a;i<=b;i++)if(done.has(i))n++;return n};
 const pct=(n,total)=>Math.round(n/total*100);
 const progressPanel=()=>{const p=phases[phaseKey],n=count(p.start,p.end),all=done.size;return `<section class="progress-panel" aria-label="Study progress"><div class="progress-panel-top"><div><h2>Your study progress</h2><p>Checked units are saved automatically in this browser.</p></div><div class="progress-total" id="phaseProgressCount">${n}/${p.end-p.start+1}</div></div><div class="progress-track"><div class="progress-fill" id="phaseProgressFill" style="width:${pct(n,p.end-p.start+1)}%"></div></div><div class="progress-meta"><span id="phaseProgressPct">${pct(n,p.end-p.start+1)}% of this phase</span><span id="overallProgress">${all}/145 units overall</span></div></section>`};
 if(phaseKey){const hero=document.querySelector('.hero');if(hero)hero.insertAdjacentHTML('afterend',progressPanel());
  document.querySelectorAll('.unit-item').forEach(li=>{const numEl=li.querySelector('.unit-number');if(!numEl)return;const m=numEl.textContent.match(/\\d+/);if(!m)return;const n=Number(m[0]);const label=document.createElement('label');label.className='unit-done';label.innerHTML=`<input type="checkbox" data-unit="${n}" aria-label="Mark unit ${String(n).padStart(3,'0')} as completed"><span>Done</span>`;li.appendChild(label);});
 }
 const render=()=>{done=read();document.querySelectorAll('[data-unit]').forEach(input=>{const n=Number(input.dataset.unit);input.checked=done.has(n);input.closest('.unit-item')?.classList.toggle('is-complete',input.checked)});
  if(phaseKey){const p=phases[phaseKey],n=count(p.start,p.end),total=p.end-p.start+1;const c=document.getElementById('phaseProgressCount'),f=document.getElementById('phaseProgressFill'),q=document.getElementById('phaseProgressPct'),o=document.getElementById('overallProgress');if(c)c.textContent=`${n}/${total}`;if(f)f.style.width=pct(n,total)+'%';if(q)q.textContent=pct(n,total)+'% of this phase';if(o)o.textContent=`${done.size}/145 units overall`;}
  const total=document.getElementById('homeOverallCount'),fill=document.getElementById('homeOverallFill'),p=document.getElementById('homeOverallPct');if(total)total.textContent=`${done.size}/145`;if(fill)fill.style.width=pct(done.size,145)+'%';if(p)p.textContent=pct(done.size,145)+'% complete';
  Object.entries(phases).forEach(([k,v])=>{const el=document.getElementById('home-'+k);if(el)el.textContent=`${count(v.start,v.end)}/${v.end-v.start+1}`;});
 };
 document.addEventListener('change',e=>{if(!e.target.matches('[data-unit]'))return;const n=Number(e.target.dataset.unit);if(e.target.checked)done.add(n);else done.delete(n);if(!save(done)){alert('The browser could not save your progress. Check the storage settings.');}render();});
 const home=document.getElementById('home-progress');if(home){home.innerHTML=`<h2>Your learning progress</h2><p>Your completed units are shared across all three phases on this browser.</p><div class="progress-panel-top" style="margin-top:12px"><strong id="homeOverallCount">${done.size}/145</strong><strong id="homeOverallPct">${pct(done.size,145)}% complete</strong></div><div class="progress-track"><div class="progress-fill" id="homeOverallFill" style="width:${pct(done.size,145)}%"></div></div><div class="home-progress-grid"><div class="home-progress-item"><b id="home-foundations">${count(1,33)}/33</b><small>Foundations</small></div><div class="home-progress-item"><b id="home-intermediate">${count(34,95)}/62</b><small>Intermediate</small></div><div class="home-progress-item"><b id="home-consolidation">${count(96,145)}/50</b><small>Consolidation</small></div></div><p style="margin-top:12px">Progress is stored locally; it does not sync between devices.</p><button type="button" class="progress-reset" id="resetProgress">Reset all progress</button>`;}
 document.addEventListener('click',e=>{if(e.target.id!=='resetProgress')return;if(confirm('Reset all 145 completed-unit marks on this browser? This cannot be undone.')){done.clear();save(done);render();}});
 render();
})();
</script>
'''
for name in ['course-foundations.html','course-intermediate.html','course-consolidation.html']:
 p=base/name;s=p.read_text()
 # add CSS before closing style
 s=s.replace('</style>',css+'\n</style>',1)
 # add progress panel after hero section
 hero_end=s.find('</section>',s.find('<section class="hero"'))
 if hero_end<0: raise Exception('hero missing '+name)
 hero_end+=len('</section>')
 s=s[:hero_end]+'\n'+s[hero_end:]
 # Script before body close
 s=s.replace('</body>',script+'\n</body>')
 p.write_text(s)
# homepage
p=base/'index.html';s=p.read_text();s=s.replace('</style>',css+'\n</style>',1)
# insert progress panel before phase heading section
needle='<section class="section-head">'
pos=s.find(needle)
if pos<0: raise Exception('home section missing')
s=s[:pos]+'<section class="home-progress" id="home-progress" aria-label="Your learning progress"></section>\n'+s[pos:]
s=s.replace('</body>',script+'\n</body>')
p.write_text(s)
