
import json

# Load photo data
with open('photo_data.json', 'r', encoding='utf-8') as f:
    photo_data = json.load(f)

# Generate seedPhotos JavaScript array
seed_photos_js = ''
for photo in photo_data:
    seed_photos_js += f"  {{ \"Name\": \"{photo['Name']}\", \"DataUrl\": \"{photo['DataUrl']}\" }},\n"

# Full HTML template
html_template = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Our Story</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,500;0,700;1,500;1,600&family=Caveat:wght@500;700&family=Jost:wght@300;400;500;600&display=swap" rel="stylesheet">
<style>
  :root{
    --bg-deep:#180f22;
    --bg-mid:#25152e;
    --card:#2a1732;
    --card-light:#33203c;
    --gold:#d9ab77;
    --gold-soft:#e6c69a;
    --rose:#e6a2ab;
    --cream:#f6ece0;
    --cream-dim:#cdc0b4;
    --line: rgba(217,171,119,0.4);
    --shadow: 0 20px 45px rgba(0,0,0,0.45);
    --danger:#e08a8a;
  }
  *{box-sizing:border-box;}
  html{scroll-behavior:smooth;}
  body{
    margin:0;
    background:
      radial-gradient(ellipse 900px 500px at 50% -5%, rgba(230,162,171,0.13), transparent 60%),
      radial-gradient(ellipse 700px 500px at 90% 30%, rgba(217,171,119,0.08), transparent 55%),
      var(--bg-deep);
    color:var(--cream);
    font-family:'Jost', sans-serif;
    overflow-x:hidden;
  }
  h1,h2,.serif{font-family:'Playfair Display', serif;}
  .hand{font-family:'Caveat', cursive;}

  /* ---------- floating sparkles ---------- */
  #sparkles{position:fixed; inset:0; pointer-events:none; z-index:0;}
  .spark{
    position:absolute; width:3px; height:3px; border-radius:50%;
    background:var(--gold-soft); opacity:0.5;
    animation: drift linear infinite;
  }
  @keyframes drift{
    0%{ transform:translateY(0) translateX(0); opacity:0;}
    10%{opacity:0.6;}
    90%{opacity:0.4;}
    100%{ transform:translateY(-110vh) translateX(20px); opacity:0;}
  }

  /* ---------- hero ---------- */
  .hero{
    min-height:100vh;
    display:flex; flex-direction:column; align-items:center; justify-content:center;
    text-align:center; padding:8vh 6vw 6vh; position:relative; z-index:1;
  }
  .eyebrow{
    letter-spacing:0.35em; text-transform:uppercase; font-size:0.72rem;
    color:var(--gold-soft); font-weight:500; margin-bottom:1.4rem; opacity:0.85;
  }
  .hero h1{
    font-size:clamp(2.6rem, 8vw, 5.2rem);
    font-style:italic; font-weight:600; line-height:1.05; margin:0;
    color:var(--cream);
    outline:none; cursor:text; padding:0.1em 0.2em; border-radius:6px;
    transition:background .2s;
  }
  .hero h1:hover, .hero h1:focus{background:rgba(255,255,255,0.03);}
  .hero .amp{color:var(--rose); font-style:normal; padding:0 0.15em;}
  .hero p.sub{
    max-width:480px; margin:1.6rem auto 0; font-size:1.05rem; color:var(--cream-dim);
    outline:none; cursor:text; line-height:1.6;
  }
  .scroll-cue{
    margin-top:3.5rem; font-size:0.75rem; letter-spacing:0.25em; text-transform:uppercase;
    color:var(--gold-soft); opacity:0.7; display:flex; flex-direction:column; align-items:center; gap:0.5rem;
  }
  .scroll-cue .stem{width:1px; height:34px; background:linear-gradient(var(--gold), transparent); animation:pulseStem 2.2s ease-in-out infinite;}
  @keyframes pulseStem{0%,100%{opacity:0.3;}50%{opacity:1;}}

  /* ---------- section heading ---------- */
  .section-head{max-width:640px; margin:0 auto; text-align:center; padding:0 6vw;}
  .section-head .eyebrow{margin-bottom:0.8rem;}
  .section-head h2{font-size:clamp(1.9rem,4vw,2.6rem); font-weight:600; margin:0 0 0.6rem;}
  .section-head p{color:var(--cream-dim); font-size:1rem; margin:0;}

  /* ---------- timeline gallery ---------- */
  .timeline{
    position:relative; max-width:920px; margin:7rem auto 4rem; padding:2rem 6vw 2rem;
  }
  .thread{
    position:absolute; left:50%; top:0; bottom:0; width:1px;
    background:repeating-linear-gradient(to bottom, var(--line) 0 6px, transparent 6px 14px);
    transform:translateX(-50%); z-index:0;
  }
  @media (max-width:760px){ .thread{left:26px;} }

  .memory{
    position:relative; z-index:1; display:flex; width:100%; margin-bottom:4.2rem;
    animation:fadeIn .6s ease both;
  }
  @keyframes fadeIn{from{opacity:0; transform:translateY(14px);} to{opacity:1; transform:translateY(0);}}
  .memory:nth-child(odd){justify-content:flex-start;}
  .memory:nth-child(even){justify-content:flex-end;}
  .memory .node{
    position:absolute; top:38px; left:50%; transform:translate(-50%,-50%);
    width:11px; height:11px; border-radius:50%; background:var(--gold);
    box-shadow:0 0 0 5px rgba(217,171,119,0.15), 0 0 14px rgba(217,171,119,0.5);
  }
  @media (max-width:760px){ .memory .node{left:26px;} }

  .polaroid{
    width:min(320px, 78vw);
    background:var(--card-light);
    padding:14px 14px 20px;
    border-radius:3px;
    box-shadow:var(--shadow);
    transform:rotate(var(--tilt,-2deg));
    transition:transform .35s ease, box-shadow .35s ease;
    position:relative;
  }
  .memory:nth-child(even) .polaroid{--tilt:2deg;}
  .polaroid:hover{transform:rotate(0deg) translateY(-4px) scale(1.02); box-shadow:0 26px 55px rgba(0,0,0,0.55);}

  .photo-slot{
    width:100%; aspect-ratio:4/5; border-radius:2px; overflow:hidden;
    background:
      linear-gradient(160deg, rgba(255,255,255,0.03), rgba(0,0,0,0.15)),
      var(--bg-mid);
    display:flex; align-items:center; justify-content:center;
    cursor:pointer; position:relative; background-size:cover; background-position:center;
    border:1px dashed rgba(230,198,154,0.25);
  }
  .photo-slot.filled{border:none;}
  .photo-slot .hint{
    display:flex; flex-direction:column; align-items:center; gap:0.5rem;
    color:var(--gold-soft); opacity:0.75; font-size:0.8rem; text-align:center; padding:0 1rem;
    transition:opacity .2s;
  }
  .photo-slot .hint svg{width:26px; height:26px; opacity:0.85;}
  .photo-slot.filled .hint{
    display:flex; position:absolute; inset:0; margin:0; justify-content:center;
    background:rgba(24,15,34,0.55); opacity:0; backdrop-filter:blur(1px);
  }
  .photo-slot.filled:hover .hint{opacity:1;}
  .photo-slot input[type=file]{display:none;}

  .caption{
    margin-top:12px; font-family:'Caveat', cursive; font-size:1.35rem; color:var(--cream);
    outline:none; cursor:text; line-height:1.25;
  }
  .date-tag{
    margin-top:4px; font-size:0.72rem; letter-spacing:0.12em; text-transform:uppercase;
    color:var(--gold-soft); opacity:0.75; outline:none; cursor:text;
  }

  /* ---------- add memory ---------- */
  .add-wrap{display:flex; justify-content:center; margin:1rem 0 6rem; position:relative; z-index:1;}
  .add-btn{
    display:inline-flex; align-items:center; gap:0.6rem;
    background:transparent; border:1px solid var(--line); color:var(--gold-soft);
    padding:0.85rem 1.7rem; border-radius:999px; font-family:'Jost', sans-serif;
    font-size:0.9rem; letter-spacing:0.05em; cursor:pointer; transition:all .25s;
  }
  .add-btn:hover{background:rgba(217,171,119,0.1); border-color:var(--gold); transform:translateY(-2px);}

  /* ---------- note ---------- */
  .note-section{
    max-width:640px; margin:0 auto 8rem; padding:0 6vw; text-align:center; position:relative; z-index:1;
  }
  .envelope{
    margin:2.5rem auto 0; max-width:520px; background:var(--card);
    border:1px solid var(--line); border-radius:6px; padding:2.6rem 2.4rem;
    box-shadow:var(--shadow); position:relative;
  }
  .envelope:before{
    content:"♡"; position:absolute; top:-16px; left:50%; transform:translateX(-50%);
    width:32px; height:32px; background:var(--bg-deep); border:1px solid var(--line);
    border-radius:50%; display:flex; align-items:center; justify-content:center;
    color:var(--rose); font-size:0.95rem;
  }
  .note-text{
    font-family:'Caveat', cursive; font-size:1.5rem; line-height:1.5; color:var(--cream);
    outline:none; cursor:text; min-height:110px;
  }
  .signed{margin-top:1.4rem; font-family:'Caveat', cursive; font-size:1.3rem; color:var(--gold-soft); outline:none; cursor:text;}

  footer{
    text-align:center; padding:1rem 6vw 3.5rem; color:var(--cream-dim);
    font-size:0.78rem; letter-spacing:0.08em; opacity:0.55; position:relative; z-index:1;
  }
  footer .reset-link{
    color:var(--cream-dim); text-decoration:underline; cursor:pointer; opacity:0.8; background:none; border:none;
    font-family:inherit; font-size:inherit; letter-spacing:inherit; padding:0; margin-top:0.4rem; display:inline-block;
  }

  .loading-row{
    display:flex; align-items:center; justify-content:center; gap:0.6rem;
    padding:3rem 0; color:var(--gold-soft); font-size:0.85rem; letter-spacing:0.08em; opacity:0.8;
  }
  .spin{
    width:16px; height:16px; border-radius:50%; border:2px solid rgba(230,198,154,0.25);
    border-top-color:var(--gold-soft); animation:spin 0.9s linear infinite;
  }
  @keyframes spin{ to{ transform:rotate(360deg);} }

  .save-badge{
    position:fixed; bottom:22px; right:22px; z-index:20;
    background:var(--card); border:1px solid var(--line); color:var(--gold-soft);
    padding:0.55rem 1rem; border-radius:999px; font-size:0.78rem; letter-spacing:0.04em;
    box-shadow:var(--shadow); display:flex; align-items:center; gap:0.5rem;
    opacity:0; transform:translateY(8px); transition:opacity .3s, transform .3s; pointer-events:none;
  }
  .save-badge.show{opacity:1; transform:translateY(0);}
  .save-badge .dot{width:6px; height:6px; border-radius:50%; background:var(--rose);}

  /* rising hearts */
  .rise-heart{
    position:fixed; bottom:-30px; font-size:1.1rem; color:var(--rose);
    pointer-events:none; z-index:5; animation:rise 3.2s ease-in forwards; opacity:0.9;
  }
  @keyframes rise{
    0%{ transform:translateY(0) scale(0.8); opacity:0;}
    12%{opacity:0.9;}
    100%{ transform:translateY(-70vh) translateX(var(--drift,0px)) scale(1); opacity:0;}
  }

  @media (prefers-reduced-motion: reduce){
    *{animation-duration:0.001ms !important; animation-iteration-count:1 !important; transition-duration:0.001ms !important;}
  }

  :focus-visible{outline:2px solid var(--gold); outline-offset:3px;}
</style>
</head>
<body>

<div id="sparkles"></div>

<section class="hero">
  <div class="eyebrow">Since 17.04.2026</div>
  <h1 contenteditable="true" spellcheck="false">Adam<span class="amp">&amp;</span>Mariem</h1>
  <p class="sub" contenteditable="true" spellcheck="false">Every little moment we've stolen together, kept safe in one place.</p>
  <div class="scroll-cue"><span>scroll</span><span class="stem"></span></div>
</section>

<div class="section-head">
  <div class="eyebrow">Our timeline</div>
  <h2>Every memory, in order</h2>
</div>

<div class="timeline" id="timeline">
  <div class="thread"></div>
</div>

<div class="add-wrap">
  <button class="add-btn" id="addMemory">
    <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 5v14M5 12h14"></svg>
    Add another memory
  </button>
</div>

<div class="note-section">
  <div class="eyebrow">One more thing</div>
  <h2 style="font-size:clamp(1.7rem,4vw,2.2rem);">A note, sealed just for you</h2>
  <div class="envelope">
    <div class="note-text" contenteditable="true" spellcheck="false">Every photo above is a moment I never want to forget. Thank you for being the best part of my everyday. I love you.</div>
    <div class="signed" contenteditable="true" spellcheck="false">forever together A&amp;M</div>
  </div>
</div>

<div class="save-badge" id="saveBadge"><span class="dot"></span><span id="saveBadgeText">Saved</span></div>

<footer>
  made with love, one memory at a time
  <br>
  <button class="reset-link" id="resetAll">clear all saved memories</button>
</footer>

<script>
(function(){
  const timeline = document.getElementById('timeline');
  const tilts = [-3,2,-2,3,-1.5,2.5];
  const INDEX_KEY = 'us-adam-mariem:index';
  const photoKey = id => 'us-adam-mariem:photo:' + id;
  const badge = document.getElementById('saveBadge');
  const badgeText = document.getElementById('saveBadgeText');
  const storageOK = !!(window.storage && window.storage.get && window.storage.set);

  // All photo data embedded
  const seedPhotos = [
'''

rest_of_script = '''
  ];

  // Create seed index
  const dates = [
    '29.06.2026',
    '30.06.2026',
    '29.06.2026',
    '29.06.2026',
    '29.06.2026',
    '29.06.2026',
    '29.06.2026',
    '20.05.2026',
    '30.04.2026',
    '4.05.2026',
    '30.04.2026',
    '30.04.2026',
    '5.05.2026',
    '5.05.2026',
    '30.06.2026',
    '29.06.2026',
    '29.06.2026',
    '30.06.2026',
    '30.06.2026'
  ];
  const seedIndex = seedPhotos.map((_, i) => ({
    id: `img-${i}`,
    caption: '',
    date: dates[i] || '',
    hasPhoto: true
  }));

  function svgIcon(){
    return '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><rect x="3" y="5" width="18" height="14" rx="2"/><circle cx="8.5" cy="10.5" r="1.5"/><path d="M21 15l-5-5-4 4-2-2-5 5"/></svg>';
  }
  function swapIcon(){
    return '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M17 2l4 4-4 4"/><path d="M3 11V9a4 4 0 0 1 4-4h14"/><path d="M7 22l-4-4 4-4"/><path d="M21 13v2a4 4 0 0 1-4 4H3"/></svg>';
  }

  function flashBadge(text){
    badgeText.textContent = text;
    badge.classList.add('show');
    clearTimeout(flashBadge._t);
    flashBadge._t = setTimeout(()=> badge.classList.remove('show'), 1800);
  }

  // ---------- storage helpers ----------
  async function loadIndex(){
    if(!storageOK) return null;
    try{
      const res = await window.storage.get(INDEX_KEY, false);
      return res ? JSON.parse(res.value) : [];
    }catch(e){ return []; }
  }
  async function saveIndex(index){
    if(!storageOK) return;
    try{ await window.storage.set(INDEX_KEY, JSON.stringify(index), false); flashBadge('Saved'); }
    catch(e){ console.error('save index failed', e); flashBadge('Could not save'); }
  }
  async function loadPhoto(id){
    if(!storageOK) return null;
    try{
      const res = await window.storage.get(photoKey(id), false);
      return res ? res.value : null;
    }catch(e){ return null; }
  }
  async function savePhoto(id, dataUrl){
    if(!storageOK) return false;
    try{ await window.storage.set(photoKey(id), dataUrl, false); return true; }
    catch(e){ console.error('save photo failed', e); flashBadge('Photo too large'); return false; }
  }
  async function deletePhoto(id){
    if(!storageOK) return;
    try{ await window.storage.delete(photoKey(id), false); }catch(e){}
  }

  // ---------- image compression so photos fit comfortably under the storage limit ----------
  function compressImage(file, maxDim, quality){
    return new Promise((resolve, reject)=>{
      const reader = new FileReader();
      reader.onerror = reject;
      reader.onload = (e)=>{
        const img = new Image();
        img.onerror = reject;
        img.onload = ()=>{
          let w = img.width, h = img.height;
          if(w > h && w > maxDim){ h = Math.round(h * maxDim / w); w = maxDim; }
          else if(h >= w && h > maxDim){ w = Math.round(w * maxDim / h); h = maxDim; }
          const canvas = document.createElement('canvas');
          canvas.width = w; canvas.height = h;
          canvas.getContext('2d').drawImage(img, 0, 0, w, h);
          resolve(canvas.toDataURL('image/jpeg', quality));
        };
        img.src = e.target.result;
      };
      reader.readAsDataURL(file);
    });
  }
  async function compressUnderLimit(file){
    let dim = 1400, q = 0.82, dataUrl = await compressImage(file, dim, q);
    let tries = 0;
    while(dataUrl.length > 1_400_000 && tries < 5){
      dim = Math.round(dim * 0.8);
      q = Math.max(0.5, q - 0.1);
      dataUrl = await compressImage(file, dim, q);
      tries++;
    }
    return dataUrl;
  }

  function escapeHtml(s){
    return s.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
  }

  let liveEntries = [];

  // ---------- rendering ----------
  function makeCard(entry, idx){
    const wrap = document.createElement('div');
    wrap.className = 'memory';
    wrap.dataset.id = entry.id;
    wrap.innerHTML = `
      <div class="node"></div>
      <div class="polaroid" style="--tilt:${tilts[idx % tilts.length]}deg">
        <label class="photo-slot">
          <input type="file" accept="image/*">
          <span class="hint">${svgIcon()}<span>click to add a photo</span></span>
        </label>
        <div class="caption" contenteditable="true" spellcheck="false">${entry.caption ? escapeHtml(entry.caption) : ''}</div>
        <div class="date-tag" contenteditable="true" spellcheck="false">${entry.date ? escapeHtml(entry.date) : ''}</div>
      </div>
    `;
    timeline.appendChild(wrap);

    const slot = wrap.querySelector('.photo-slot');
    const input = wrap.querySelector('input[type=file]');
    const caption = wrap.querySelector('.caption');
    const dateTag = wrap.querySelector('.date-tag');

    function setFilledHint(){
      slot.querySelector('.hint').innerHTML = swapIcon() + '<span>click to change photo</span>';
    }

    input.addEventListener('change', async (e)=>{
      const file = e.target.files[0];
      if(!file) return;
      slot.querySelector('.hint').innerHTML = '<span>saving...</span>';
      const dataUrl = await compressUnderLimit(file);
      slot.style.backgroundImage = `url(${dataUrl})`;
      slot.classList.add('filled');
      setFilledHint();
      const ok = await savePhoto(entry.id, dataUrl);
      entry.hasPhoto = ok;
      await persistCurrentOrder();
    });

    async function persistCurrentOrder(){
      const index = [...timeline.querySelectorAll('.memory')].map(el => {
        const id = el.dataset.id;
        const found = liveEntries.find(x=>x.id===id) || {id, hasPhoto:false};
        return {
          id,
          caption: el.querySelector('.caption').textContent.trim(),
          date: el.querySelector('.date-tag').textContent.trim(),
          hasPhoto: found.hasPhoto
        };
      });
      liveEntries = index;
      await saveIndex(index);
    }

    caption.addEventListener('blur', persistCurrentOrder);
    dateTag.addEventListener('blur', persistCurrentOrder);

    return { entry, slot, wrap, setFilledHint };
  }

  async function init(){
    const loadingRow = document.createElement('div');
    loadingRow.className = 'loading-row';
    loadingRow.innerHTML = '<span class="spin"></span><span>gathering your memories...</span>';
    timeline.appendChild(loadingRow);

    let index = await loadIndex();
    if(index === null || index.length === 0){
      index = seedIndex;
    }
    liveEntries = index;
    loadingRow.remove();

    for(let i=0;i<index.length;i++){
      const { slot, setFilledHint } = makeCard(index[i], i);
      // Check if we have a saved photo, otherwise use the embedded one
      let dataUrl = null;
      if (index[i].hasPhoto) {
        dataUrl = await loadPhoto(index[i].id);
      }
      if (!dataUrl && i < seedPhotos.length) {
        dataUrl = seedPhotos[i].DataUrl;
      }
      if (dataUrl) {
        slot.style.backgroundImage = `url(${dataUrl})`;
        slot.classList.add('filled');
        setFilledHint();
      }
    }

    if(!storageOK){
      flashBadge('Storage unavailable — not saved');
    }
  }

  document.getElementById('addMemory').addEventListener('click', async ()=>{
    const id = 'm-' + Date.now();
    const entry = {id, caption:'', date:'', hasPhoto:false};
    liveEntries.push(entry);
    const { wrap } = makeCard(entry, liveEntries.length - 1);
    await saveIndex(liveEntries);
    wrap.scrollIntoView({behavior:'smooth', block:'center'});
    setTimeout(()=> wrap.querySelector('.caption').focus(), 400);
  });

  document.getElementById('resetAll').addEventListener('click', async ()=>{
    if(!confirm('Clear every saved photo and caption? This cannot be undone.')) return;
    for(const e of liveEntries){
      if(e.hasPhoto && storageOK){
        try{ await window.storage.delete(photoKey(e.id), false); }catch(err){}
      }
    }
    if(storageOK){ try{ await window.storage.delete(INDEX_KEY, false); }catch(err){} }
    location.reload();
  });

  init();

  // ambient sparkles
  const sparkleLayer = document.getElementById('sparkles');
  const reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if(!reduced){
    for(let i=0;i<26;i++){
      const s = document.createElement('div');
      s.className = 'spark';
      s.style.left = Math.random()*100+'vw';
      s.style.bottom = (Math.random()*20-10)+'vh';
      s.style.animationDuration = (8+Math.random()*10)+'s';
      s.style.animationDelay = (Math.random()*10)+'s';
      sparkleLayer.appendChild(s);
    }
  }

  // gentle heart burst on note click
  function burst(x,y){
    if(reduced) return;
    for(let i=0;i<6;i++){
      const h = document.createElement('div');
      h.className = 'rise-heart';
      h.textContent = '♡';
      h.style.left = (x + (Math.random()*40-20)) + 'px';
      h.style.bottom = (window.innerHeight - y) + 'px';
      h.style.setProperty('--drift', (Math.random()*60-30)+'px');
      document.body.appendChild(h);
      setTimeout(()=>h.remove(), 3300);
    }
  }
  document.querySelector('.envelope').addEventListener('click', (e)=> burst(e.clientX, e.clientY));
})();
</script>

</body>
</html>
'''

# Combine everything
final_html = html_template + seed_photos_js + rest_of_script

# Write complete index.html
with open('index.html', 'w', encoding='utf-8') as f:
    f.write(final_html)

print('Done! index.html has been created with all 19 photos embedded.')
