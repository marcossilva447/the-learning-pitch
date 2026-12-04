from pathlib import Path
import re,json
b=Path('/mnt/data/tlp_work')
files={'foundations':'course-foundations.html','intermediate':'course-intermediate.html','consolidation':'course-consolidation.html'}
ids={k:sorted(set(map(int,re.findall(r'UNIT\s*(\d+)',(b/f).read_text())))) for k,f in files.items()}
js=f'''<script>
(()=>{{
 const KEY='the-learning-pitch-progress-v1';
 const phaseUnits={json.dumps(ids)};
 const phaseLabels={{foundations:'Foundations',intermediate:'Intermediate',consolidation:'Consolidation'}};
 const phaseKey=location.pathname.includes('course-foundations')?'foundations':location.pathname.includes('course-intermediate')?'intermediate':location.pathname.includes('course-consolidation')?'consolidation':null;
 const read=()=>{{try{{const v=JSON.parse(localStorage.getItem(KEY)||'[]');return new Set(Array.isArray(v)?v.filter(n=>Number.isInteger(n)&&n>=1&&n<=145):[])}}catch(e){{return new Set()}}}};
 const save=set=>{{try{{localStorage.setItem(KEY,JSON.stringify([...set].sort((a,b)=>a-b)));return true}}catch(e){{return false}}}};
 let done=read();
 const count=arr=>arr.filter(n=>done.has(n)).length;
 const pct=(n,total)=>total?Math.round(n/total*100):0;
 if(phaseKey){{
  const units=phaseUnits[phaseKey];
  const panel=`<section class="progress-panel" aria-label="Study progress"><div class="progress-panel-top"><div><h2>Your study progress</h2><p>Checked units are saved automatically in this browser.</p></div><div class="progress-total" id="phaseProgressCount">${{count(units)}}/${{units.length}}</div></div><div class="progress-track"><div class="progress-fill" id="phaseProgressFill" style="width:${{pct(count(units),units.length)}}%"></div></div><div class="progress-meta"><span id="phaseProgressPct">${{pct(count(units),units.length)}}% of this phase</span><span id="overallProgress">${{done.size}}/145 units overall</span></div></section>`;
  document.querySelector('.hero')?.insertAdjacentHTML('afterend',panel);
  document.querySelectorAll('.unit-item').forEach(li=>{{const numEl=li.querySelector('.unit-number');if(!numEl)return;const m=numEl.textContent.match(/\\d+/);if(!m)return;const n=Number(m[0]);const label=document.createElement('label');label.className='unit-done';label.innerHTML=`<input type="checkbox" data-unit="${{n}}" aria-label="Mark unit ${{String(n).padStart(3,'0')}} as completed"><span>Done</span>`;li.appendChild(label);}});
 }}
 const render=()=>{{done=read();document.querySelectorAll('[data-unit]').forEach(input=>{{const n=Number(input.dataset.unit);input.checked=done.has(n);input.closest('.unit-item')?.classList.toggle('is-complete',input.checked)}});
  if(phaseKey){{const units=phaseUnits[phaseKey],n=count(units),total=units.length;const c=document.getElementById('phaseProgressCount'),f=document.getElementById('phaseProgressFill'),q=document.getElementById('phaseProgressPct'),o=document.getElementById('overallProgress');if(c)c.textContent=`${{n}}/${{total}}`;if(f)f.style.width=pct(n,total)+'%';if(q)q.textContent=pct(n,total)+'% of this phase';if(o)o.textContent=`${{done.size}}/145 units overall`;}}
  const total=document.getElementById('homeOverallCount'),fill=document.getElementById('homeOverallFill'),p=document.getElementById('homeOverallPct');if(total)total.textContent=`${{done.size}}/145`;if(fill)fill.style.width=pct(done.size,145)+'%';if(p)p.textContent=pct(done.size,145)+'% complete';
  Object.entries(phaseUnits).forEach(([k,arr])=>{{const el=document.getElementById('home-'+k);if(el)el.textContent=`${{count(arr)}}/${{arr.length}}`;}});
 }};
 document.addEventListener('change',e=>{{if(!e.target.matches('[data-unit]'))return;const n=Number(e.target.dataset.unit);if(e.target.checked)done.add(n);else done.delete(n);if(!save(done))alert('The browser could not save your progress. Check the storage settings.');render();}});
 const home=document.getElementById('home-progress');if(home){{home.innerHTML=`<h2>Your learning progress</h2><p>Your completed units are shared across all three phases on this browser.</p><div class="progress-panel-top" style="margin-top:12px"><strong id="homeOverallCount">${{done.size}}/145</strong><strong id="homeOverallPct">${{pct(done.size,145)}}% complete</strong></div><div class="progress-track"><div class="progress-fill" id="homeOverallFill" style="width:${{pct(done.size,145)}}%"></div></div><div class="home-progress-grid"><div class="home-progress-item"><b id="home-foundations">${{count(phaseUnits.foundations)}}/${{phaseUnits.foundations.length}}</b><small>Foundations</small></div><div class="home-progress-item"><b id="home-intermediate">${{count(phaseUnits.intermediate)}}/${{phaseUnits.intermediate.length}}</b><small>Intermediate</small></div><div class="home-progress-item"><b id="home-consolidation">${{count(phaseUnits.consolidation)}}/${{phaseUnits.consolidation.length}}</b><small>Consolidation</small></div></div><p style="margin-top:12px">Progress is stored locally; it does not sync between devices.</p><button type="button" class="progress-reset" id="resetProgress">Reset all progress</button>`;}}
 document.addEventListener('click',e=>{{if(e.target.id!=='resetProgress')return;if(confirm('Reset all completed-unit marks on this browser? This cannot be undone.')){{done.clear();save(done);render();}}}});
 render();
}})();
</script>'''
for name in ['index.html',*files.values()]:
 p=b/name;s=p.read_text()
 # replace last inline script added previously, identifiable by KEY string
 s=re.sub(r'<script>\s*\(\(\)=>\{\s*const KEY=\'the-learning-pitch-progress-v1\';.*?</script>',lambda m: js,s,flags=re.S)
 p.write_text(s)
print(ids)
