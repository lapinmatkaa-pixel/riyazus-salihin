import re, os, time

with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

# 1. Eski veya bozuk script bloklarini tamamen temizle
html = re.sub(r'<script id="quranModuleScript">[\s\S]*?</script>\s*', '', html)
html = re.sub(r'<script id="esmaZikirScript">[\s\S]*?</script>\s*', '', html)

# 2. Buton etiketlerini temizle ve dogru onclick baglantilarini garantiye al
html = re.sub(r'<button id="quranQuickBtn"[^>]*>.*?</button>',
    '<button id="quranQuickBtn" onclick="openQuranHub(\'surahs\')" style="background:rgba(52,211,153,0.2);color:#6ee7b7;border:1px solid #10b981;padding:5px 10px;border-radius:8px;font-weight:600;cursor:pointer;">📖 Kur&#39;an-ı Kerim</button>', html)

html = re.sub(r'<button id="esmaZikirBtn"[^>]*>.*?</button>',
    '<button id="esmaZikirBtn" onclick="openEsmaZikirHub(\'esma\')" style="background:rgba(251,191,36,0.22);color:#fde68a;border:1px solid #f59e0b;padding:5px 10px;border-radius:8px;font-weight:600;cursor:pointer;">🤲 Esma &amp; Zikir</button>', html)

# 3. Hatasiz Kur'an-i Kerim Modulu (Raw String - Zero SyntaxError)
quran_js = r"""<script id="quranModuleScript">
let QURAN_DATA=null,Q_TAB="surahs",Q_SURAH=1,Q_RECITER="ar.alafasy",Q_AUTOPLAY=false;
const TECVID_LESSONS=[
  {id:"izhar",title:"1. İzhâr (Açık Okuma)",rule:"Tenvin veya sakin nûn'dan (نْ) sonra boğaz harflerinden (ء ه ع ح غ خ) biri gelirse nûn sesi tutulmadan açık ve net okunur.",ex:"مَنْ اٰمَنَ (Men âmene) — Bakara 2/62",q:"Aşağıdakilerden hangisi İzhâr harflerinden biridir?",opts:["ع (Ayn)","ب (Be)","م (Mim)"],ans:0},
  {id:"idgam",title:"2. İdğâm-ı Meal-Gunne & Bilâ-Gunne",rule:"Sakin nûn veya tenvinden sonra (ي م ن و) gelirse genizden ses getirilerek (gunneli) katılır; (ل ر) gelirse gunnesiz katılır.",ex:"مَنْ يَقُولُ (Mey-yekûlü) • مِنْ رَبِّهِمْ (Mir-rabbihim)",q:"Tenvinden sonra 'ل' veya 'ر' harfi gelirse hangi tecvid oluşur?",opts:["İdğâm-ı Bilâ-Gunne","İklâb","İhfâ"],ans:0},
  {id:"iklab",title:"3. İklâb (Çevirme)",rule:"Tenvin veya sakin nûn'dan sonra yalnız 'ب' (Be) harfi gelirse sakin nûn sesi gizli bir 'م' (Mim) sesine çevrilerek gunneli okunur.",ex:"مِنْ بَعْدِ (Mim-ba'di) — Bakara 2/27",q:"İklâb kuralı hangi tek harf ile meydana gelir?",opts:["ب (Be)","ق (Kaf)","ط (Tı)"],ans:0},
  {id:"ihfa",title:"4. İhfâ (Gizleme)",rule:"Tenvin veya sakin nûn'dan sonra 15 ihfâ harfinden (ت ث ج د ذ ز س ش ص ض ط ظ ف ق ك) biri gelirse nûn sesi dil damağa değdirilmeden genizde gizlenir.",ex:"اِنْ كُنْتُمْ (İn-küntüm) • مَنْ ذَا الَّذ۪ي",q:"İhfâ harfleri toplam kaç tanedir?",opts:["15 harf","6 harf","4 harf"],ans:0},
  {id:"kalkale",title:"5. Kalkale (Vurgulu Titretme)",rule:"(ق ط ب ج د — Kutb-u Ced) harflerinden biri kelime ortasında veya sonunda cezimli (sakin) olarak gelirse mahrecinden kuvvetlice vurgulanarak okunur.",ex:"قُلْ هُوَ اللّٰهُ اَحَدٌ (Ehad!) — İhlâs 112/1",q:"Kalkale harflerini birleştiren meşhur terkip hangisidir?",opts:["قُطْبُ جَدٍّ (Kutb-u Ced)","يَرْمَلُونَ (Yermelûn)","أَخِي هَاكَ"],ans:0},
  {id:"med",title:"6. Med Çeşitleri (Uzatma Kuralları)",rule:"Harf-i Med (ا و ي) bulunduğunda 1 elif uzatmak Medd-i Tabiî; hemze aynı kelimedeyse Medd-i Muttasıl (4 elif), ayrı kelimedeyse Medd-i Munfasıl olur.",ex:"جَٓاءَ (Muttasıl) • اِنَّٓا اَعْطَيْنَاكَ (Munfasıl)",q:"Harf-i medden sonra sebeb-i med olan hemze aynı kelimede bulunursa ne olur?",opts:["Medd-i Muttasıl","Medd-i Tabiî","Medd-i Lîn"],ans:0}
];
function getQFavs(){try{return JSON.parse(localStorage.getItem("rs_quran_favs")||"[]");}catch(e){return[];}}
function toggleQFav(key){const f=getQFavs(),i=f.indexOf(key);i>-1?f.splice(i,1):f.push(key);localStorage.setItem("rs_quran_favs",JSON.stringify(f));openQuranHub(Q_TAB,Q_SURAH);}
function getHifzMap(){try{return JSON.parse(localStorage.getItem("rs_hifz_progress")||"{}");}catch(e){return{};}}
function cycleHifzState(sNum){const m=getHifzMap(),cur=m[sNum]||0;m[sNum]=(cur+1)%3;localStorage.setItem("rs_hifz_progress",JSON.stringify(m));openQuranHub("hifz");}
function checkTecvidQuiz(lid,optIdx,ansIdx){const el=document.getElementById("tq_"+lid);if(!el)return;el.innerHTML=optIdx===ansIdx?'<span style="color:#34d399;font-weight:700;">✅ Doğru! Tebrikler.</span>':'<span style="color:#f87171;font-weight:700;">❌ Yanlış, kuralı tekrar inceleyiniz.</span>';}
async function ensureQuranData(){
  if(QURAN_DATA)return QURAN_DATA;
  const r=await fetch("data/quran.json?v="+Date.now());
  if(!r.ok)throw new Error("HTTP "+r.status);
  QURAN_DATA=await r.json();return QURAN_DATA;
}
function playGlobalAyah(gNum,sNum,idxInSurah){
  const au=document.getElementById("quranGlobalAudio");if(!au)return;
  au.src="https://cdn.islamic.network/quran/audio/128/"+Q_RECITER+"/"+gNum+".mp3";
  au.play().catch(()=>alert("Ses dosyası yüklenemedi, internet bağlantınızı kontrol edin."));
  const st=document.getElementById("qAudioNow");if(st)st.textContent="🔊 Okunan Ayet: "+sNum+". Sure, "+(idxInSurah+1)+". Ayet";
  au.onended=()=>{if(Q_AUTOPLAY&&QURAN_DATA){const sr=QURAN_DATA[sNum-1];if(sr&&sr.a[idxInSurah+1])playGlobalAyah(sr.a[idxInSurah+1][1],sNum,idxInSurah+1);}};
}
async function openQuranHub(tab,surahNo){
  Q_TAB=tab||"surahs";if(surahNo)Q_SURAH=surahNo;
  const el=document.getElementById("hadisList")||document.body;
  const prevQ=(document.getElementById("qSurahFilter")?.value||document.getElementById("qAyahSearchInp")?.value||"");
  el.innerHTML='<div class="card" style="text-align:center;padding:18px;">⏳ Kur&#39;an-ı Kerim Kütüphanesi (114 Sure / 6.236 Ayet) yükleniyor...</div>';
  el.scrollIntoView({behavior:"smooth",block:"start"});
  let qData;
  try{qData=await ensureQuranData();}catch(err){el.innerHTML='<div class="card" style="color:#f87171;">⚠️ Kur&#39;an verisi yüklenemedi: '+err.message+' <button onclick="location.reload()">Yenile</button></div>';return;}
  const favs=getQFavs(),hifz=getHifzMap();
  let body="";
  if(Q_TAB==="surahs"){
    const qf=prevQ.toLowerCase();
    const list=qData.filter(s=>!qf||s.t.toLowerCase().includes(qf)||String(s.n)===qf);
    body=`<div style="margin-top:8px;"><input id="qSurahFilter" value="${prevQ.replace(/"/g,"&quot;")}" oninput="openQuranHub('surahs')" placeholder="Sure adı veya numarası ara (örn: Yâsîn, Kehf, 36)..." style="width:100%;padding:8px;border-radius:7px;background:rgba(0,0,0,0.35);color:inherit;border:1px solid rgba(255,255,255,0.2);"/></div>
    <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(165px,1fr));gap:7px;margin-top:8px;">
      ${list.map(s=>`<div onclick="openQuranHub('read',${s.n})" style="cursor:pointer;padding:9px;border-radius:8px;background:rgba(255,255,255,0.04);border:1px solid rgba(255,255,255,0.09);display:flex;justify-content:space-between;align-items:center;">
        <div><strong style="font-size:0.84rem;color:#fcd34d;">${s.n}. ${s.t}</strong><div style="font-size:0.7rem;opacity:0.75;">${s.tp} • ${s.a.length} Ayet</div></div>
        <div dir="rtl" style="font-size:1rem;color:#34d399;">${s.ar}</div>
      </div>`).join("")}
    </div>`;
  }else if(Q_TAB==="read"){
    const sr=qData[Q_SURAH-1]||qData[0];
    body=`<div class="card" style="margin-top:8px;background:rgba(16,185,129,0.1);border:1px solid rgba(16,185,129,0.35);">
      <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:6px;">
        <div><strong style="font-size:1rem;color:#34d399;">${sr.n}. ${sr.t} Suresi</strong> <span dir="rtl" style="font-size:1.1rem;color:#fcd34d;margin-left:6px;">${sr.ar}</span></div>
        <div style="display:flex;gap:4px;">
          <button onclick="openQuranHub('read',${Math.max(1,sr.n-1)})">← Önceki</button>
          <button onclick="openQuranHub('read',${Math.min(114,sr.n+1)})">Sonraki →</button>
        </div>
      </div>
      <div style="display:flex;gap:6px;flex-wrap:wrap;align-items:center;margin-top:8px;">
        <select onchange="Q_RECITER=this.value" style="padding:4px 8px;border-radius:6px;background:rgba(0,0,0,0.35);color:inherit;font-size:0.75rem;">
          <option value="ar.alafasy" ${Q_RECITER==="ar.alafasy"?"selected":""}>🎙️ Mishary Alafasy</option>
          <option value="ar.abdulbasitmurattal" ${Q_RECITER==="ar.abdulbasitmurattal"?"selected":""}>🎙️ Abdülbasit Abdüssamed</option>
          <option value="ar.husary" ${Q_RECITER==="ar.husary"?"selected":""}>🎙️ Mahmûd Halil Husarî</option>
        </select>
        <button onclick="Q_AUTOPLAY=true;playGlobalAyah(${sr.a[0][1]},${sr.n},0)" style="background:#10b981;color:#052e16;border:none;padding:4px 10px;border-radius:6px;font-weight:700;font-size:0.75rem;cursor:pointer;">▶️ Sureyi Dinle</button>
        <span id="qAudioNow" style="font-size:0.73rem;opacity:0.85;"></span>
      </div>
      <audio id="quranGlobalAudio" controls style="width:100%;height:32px;margin-top:6px;"></audio>
    </div>
    ${sr.n!==1&&sr.n!==9?'<div dir="rtl" style="text-align:center;font-size:1.2rem;color:#fcd34d;margin:10px 0;">بِسْمِ اللّٰهِ الرَّحْمٰنِ الرَّح۪يمِ</div>':""}
    <div style="display:flex;flex-direction:column;gap:8px;margin-top:8px;">
      ${sr.a.map((ay,idx)=>{const fk=sr.n+":"+ay[0],isF=favs.includes(fk);return`<div class="card" style="padding:10px;">
        <div style="display:flex;justify-content:space-between;align-items:center;">
          <span style="font-size:0.74rem;font-weight:700;color:#60a5fa;">${sr.t} ${sr.n}:${ay[0]}</span>
          <div style="display:flex;gap:5px;">
            <button onclick="Q_AUTOPLAY=false;playGlobalAyah(${ay[1]},${sr.n},${idx})" style="padding:2px 7px;font-size:0.72rem;border-radius:5px;cursor:pointer;">🔊 Dinle</button>
            <button onclick="toggleQFav('${fk}')" style="padding:2px 7px;font-size:0.72rem;border-radius:5px;cursor:pointer;color:${isF?"#fbbf24":"inherit"};">${isF?"★ Favori":"☆ Favori"}</button>
          </div>
        </div>
        <div dir="rtl" style="font-size:1.25rem;line-height:1.95;margin:8px 0;text-align:right;color:#f8fafc;">${ay[2]}</div>
        <div style="font-size:0.82rem;opacity:0.92;line-height:1.5;">${ay[3]}</div>
      </div>`;}).join("")}
    </div>`;
  }else if(Q_TAB==="search"||Q_TAB==="favs"){
    const term=prevQ.trim().toLowerCase();
    let matches=[];
    for(const sr of qData){
      for(const ay of sr.a){
        const fk=sr.n+":"+ay[0];
        if(Q_TAB==="favs"&&!favs.includes(fk))continue;
        if(Q_TAB==="search"&&(!term||!ay[3].toLowerCase().includes(term)))continue;
        matches.push({sr,ay,fk});
        if(matches.length>=60)break;
      }
      if(matches.length>=60)break;
    }
    body=`${Q_TAB==="search"?`<div style="margin-top:8px;"><input id="qAyahSearchInp" value="${prevQ.replace(/"/g,"&quot;")}" oninput="openQuranHub('search')" placeholder="6.236 ayet mealinde kelime ara (örn: sabır, namaz, rahmet, infak)..." style="width:100%;padding:8px;border-radius:7px;background:rgba(0,0,0,0.35);color:inherit;border:1px solid rgba(255,255,255,0.2);"/></div>`:""}
    <div style="font-size:0.76rem;opacity:0.75;margin:6px 0;">${Q_TAB==="favs"?"Kayıtlı Favori Ayetler ("+favs.length+")":"Bulunan Ayetler (ilk "+matches.length+")"}</div>
    <div style="display:flex;flex-direction:column;gap:8px;">
      ${matches.length===0?'<div class="card" style="opacity:0.75;font-size:0.82rem;">Henüz eşleşen veya favori ayet bulunmuyor.</div>':matches.map(({sr,ay,fk})=>`<div class="card" style="padding:10px;">
        <div style="display:flex;justify-content:space-between;align-items:center;"><strong style="color:#fcd34d;font-size:0.8rem;">${sr.t} (${fk})</strong><div><button onclick="openQuranHub('read',${sr.n})">Sureye Git →</button> <button onclick="toggleQFav('${fk}')">★</button></div></div>
        <div dir="rtl" style="font-size:1.12rem;margin:6px 0;text-align:right;">${ay[2]}</div>
        <div style="font-size:0.8rem;opacity:0.9;">${ay[3]}</div>
      </div>`).join("")}
    </div>`;
  }else if(Q_TAB==="hifz"){
    const doneCnt=Object.values(hifz).filter(v=>v===2).length,progCnt=Object.values(hifz).filter(v=>v===1).length;
    body=`<div class="card" style="margin-top:8px;background:rgba(168,85,247,0.12);border:1px solid rgba(168,85,247,0.35);">
      <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:6px;">
        <strong style="color:#d8b4fe;">🧠 Hafızlık Takip & Ezber Planlayıcı</strong>
        <span style="font-size:0.78rem;color:#34d399;font-weight:700;">Tamamlanan: ${doneCnt}/114 Sure • Ezberlenen: ${progCnt}</span>
      </div>
      <div style="font-size:0.74rem;opacity:0.8;margin-top:4px;">Durum değiştirmek için sure kutusuna dokunun: ⬜ Başlanmadı → 🟡 Ezberleniyor → ✅ Hıfz Tamam</div>
    </div>
    <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:6px;margin-top:8px;">
      ${qData.map(s=>{const st=hifz[s.n]||0;return`<div onclick="cycleHifzState(${s.n})" style="cursor:pointer;padding:8px;border-radius:7px;background:${st===2?"rgba(16,185,129,0.2)":(st===1?"rgba(251,191,36,0.16)":"rgba(255,255,255,0.04)")};border:1px solid ${st===2?"#10b981":(st===1?"#f59e0b":"rgba(255,255,255,0.08)")};font-size:0.78rem;">
        ${st===2?"✅":(st===1?"🟡":"⬜")} <strong>${s.n}. ${s.t}</strong> <span style="opacity:0.7;">(${s.a.length})</span>
      </div>`;}).join("")}
    </div>`;
  }else if(Q_TAB==="tecvid"){
    body=TECVID_LESSONS.map(ls=>`<div class="card" style="margin-top:8px;">
      <strong style="color:#fbbf24;font-size:0.9rem;">🎓 ${ls.title}</strong>
      <div style="font-size:0.8rem;margin-top:5px;line-height:1.5;">${ls.rule}</div>
      <div dir="rtl" style="margin-top:6px;padding:7px 10px;border-radius:6px;background:rgba(0,0,0,0.28);color:#34d399;font-size:1.02rem;text-align:right;">${ls.ex}</div>
      <div style="margin-top:8px;padding-top:6px;border-top:1px solid rgba(255,255,255,0.08);font-size:0.76rem;">
        <strong>Alıştırma:</strong> ${ls.q}<br/>
        <div style="display:flex;gap:5px;flex-wrap:wrap;margin-top:5px;">
          ${ls.opts.map((op,oi)=>`<button onclick="checkTecvidQuiz('${ls.id}',${oi},${ls.ans})" style="padding:4px 8px;border-radius:6px;background:rgba(96,165,250,0.18);color:#93c5fd;border:1px solid rgba(96,165,250,0.4);cursor:pointer;font-size:0.74rem;">${op}</button>`).join("")}
        </div>
        <div id="tq_${ls.id}" style="margin-top:4px;"></div>
      </div>
    </div>`).join("");
  }
  el.innerHTML=`<div class="card" style="border:1px solid #34d399;"><div class="card-head" style="display:flex;justify-content:space-between;align-items:center;"><strong style="color:#34d399;">📖 Kur&#39;an-ı Kerim (114 Sure & Sesli Meal)</strong><button onclick="location.reload()">← Ana Liste</button></div><div style="display:flex;gap:5px;flex-wrap:wrap;margin-top:8px;"><button onclick="openQuranHub('surahs')">📚 114 Sure</button><button onclick="openQuranHub('read',${Q_SURAH})">📖 Oku & Dinle</button><button onclick="openQuranHub('search')">🔍 Ayet Ara</button><button onclick="openQuranHub('favs')">★ Favoriler (${favs.length})</button><button onclick="openQuranHub('hifz')">🧠 Hafızlık</button><button onclick="openQuranHub('tecvid')">🎓 Tecvid</button></div></div>${body}`;
  const inp=document.getElementById("qSurahFilter")||document.getElementById("qAyahSearchInp");
  if(inp){inp.focus();inp.setSelectionRange(inp.value.length,inp.value.length);}
}
</script>"""

# 4. Hatasiz Esma-ul Husna, Dualar & Dijital Tesbih Modulu (Raw String - Zero SyntaxError)
esma_js = r"""<script id="esmaZikirScript">
let ESMA_DATA=null,EZ_TAB="esma";
const AZKAR_DUA_DB=[
  {cat:"Sabah-Akşam Azkarı",title:"Seyyidü'l-İstiğfar",cnt:"Sabah 1x • Akşam 1x",ar:"اَللّٰهُمَّ اَنْتَ رَبّ۪ي لَا اِلٰهَ اِلَّا اَنْتَ خَلَقْتَن۪ي وَاَنَا عَبْدُكَ وَاَنَا عَلٰى عَهْدِكَ وَوَعْدِكَ مَا اسْتَطَعْتُ اَعُوذُ بِكَ مِنْ شَرِّ مَا صَنَعْتُ اَبُوءُ لَكَ بِنِعْمَتِكَ عَلَيَّ وَاَبُوءُ بِذَنْب۪ي فَاغْفِرْ ل۪ي فَاِنَّهُ لَا يَغْفِرُ الذُّنُوبَ اِلَّا اَنْتَ",tr:"Allâhümme ente Rabbî lâ ilâhe illâ ente halaktenî ve ene abdüke ve ene alâ ahdike ve va'dike mestata'tü, eûzü bike min şerri mâ sana'tü, ebûü leke bi-ni'metike aleyye ve ebûü bi-zenbî fağfir lî feinnehû lâ yağfiru'z-zünûbe illâ ente.",mean:"Allah'ım! Sen benim Rabbimsin, Senden başka ilah yoktur. Beni Sen yarattın ve ben Senin kulunum. Günahlarımı bağışla; çünkü günahları Senden başka bağışlayacak yoktur."},
  {cat:"Sabah-Akşam Azkarı",title:"Sabah-Akşam Korunma Duası",cnt:"Sabah 3x • Akşam 3x",ar:"بِسْمِ اللّٰهِ الَّذ۪ي لَا يَضُرُّ مَعَ اسْمِه۪ شَيْءٌ فِي الْاَرْضِ وَلَا فِي السَّمَٓاءِ وَهُوَ السَّم۪يعُ الْعَل۪يمُ",tr:"Bismillâhillezî lâ yedurru ma'asmihî şey'ün fi'l-ardı ve lâ fi's-semâi ve hüve's-Semîu'l-Alîm.",mean:"İsmiyle birlikte yerde ve gökte hiçbir şeyin zarar veremeyeceği Allah'ın adıyla! O, her şeyi hakkıyla işiten ve bilendir."},
  {cat:"Sabah-Akşam Azkarı",title:"Tevekkül Zikri (Hasbiyallâh)",cnt:"Sabah 7x • Akşam 7x",ar:"حَسْبِيَ اللّٰهُ لَا اِلٰهَ اِلَّا هُوَ عَلَيْهِ تَوَكَّلْتُ وَهُوَ رَبُّ الْعَرْشِ الْعَظ۪يمِ",tr:"Hasbiyallâhu lâ ilâhe illâ hû, aleyhi tevekkeltü ve hüve Rabbü'l-Arşi'l-Azîm.",mean:"Allah bana yeter! O'ndan başka ilah yoktur. Ben yalnız O'na tevekkül ettim ve O, yüce Arş'ın Rabbidir."},
  {cat:"Günlük Dualar",title:"Rabbenâ Âtinâ Duası",cnt:"Her Namaz Sonu",ar:"رَبَّنَٓا اٰتِنَا فِي الدُّنْيَا حَسَنَةً وَفِي الْاٰخِرَةِ حَسَنَةً وَقِنَا عَذَابَ النَّارِ",tr:"Rabbenâ âtinâ fi'd-dünyâ haseneten ve fi'l-âhirati haseneten ve kınâ azâbe'n-nâr.",mean:"Rabbimiz! Bize dünyada da iyilik ver, ahirette de iyilik ver ve bizi ateş azabından koru."},
  {cat:"Günlük Dualar",title:"Sıkıntı & Ferahlık Duası (Yûnus a.s.)",cnt:"İhtiyaç Anında",ar:"لَا اِلٰهَ اِلَّا اَنْتَ سُبْحَانَكَ اِنّ۪ي كُنْتُ مِنَ الظَّالِم۪ينَ",tr:"Lâ ilâhe illâ ente sübhâneke innî küntü mine'z-zâlimîn.",mean:"Senden başka ilah yoktur, Seni tenzih ederim; doğrusu ben kendine zulmedenlerden oldum."},
  {cat:"Günlük Dualar",title:"Rızık, İlim ve Makbul Amel Duası",cnt:"Sabah Namazı Sonu",ar:"اَللّٰهُمَّ اِنّ۪ي اَسْاَلُكَ عِلْمًا نَافِعًا وَرِزْقًا طَيِّبًا وَعَمَلًا مُتَقَبَّلًا",tr:"Allâhümme innî es'elüke ilmen nâfian ve rızkan tayyiben ve amelen mütekabbelâ.",mean:"Allah'ım! Senden faydalı ilim, helal rızık ve makbul amel dilerim."},
  {cat:"Günlük Dualar",title:"Af ve Mağfiret Duası",cnt:"Her Gece",ar:"اَللّٰهُمَّ اِنَّكَ عَفُوٌّ كَر۪يمٌ تُحِبُّ الْعَفْوَ فَاعْفُ عَنّ۪ي",tr:"Allâhümme inneke afüvvün kerîmün tuhibbü'l-afve fa'fü annî.",mean:"Allah'ım! Sen çok affedicisin, ikram sahibisin, affetmeyi seversin; beni de affeyle."}
];
const ZIKIR_PRESETS=[["Sübhânallâh","سُبْحَانَ اللّٰهِ",33],["Elhamdülillâh","اَلْحَمْدُ لِلّٰهِ",33],["Allâhu Ekber","اَللّٰهُ اَكْبَرُ",33],["Lâ ilâhe illallâh","لَا اِلٰهَ اِلَّا اللّٰهُ",100],["Estağfirullâh","اَسْتَغْفِرُ اللّٰهَ",100],["Salavat-ı Şerife","اَللّٰهُمَّ صَلِّ عَلٰى مُحَمَّدٍ",100]];
function getTesbihState(){try{return JSON.parse(localStorage.getItem("rs_digital_tesbih")||'{"label":"Sübhânallâh","ar":"سُبْحَانَ اللّٰهِ","count":0,"target":33,"totalAll":0,"vibe":true}');}catch(e){return{label:"Sübhânallâh",ar:"سُبْحَانَ اللّٰهِ",count":0,"target":33,"totalAll":0,"vibe":true};}}
function saveTesbihState(s){localStorage.setItem("rs_digital_tesbih",JSON.stringify(s));}
function tapTesbih(){const s=getTesbihState();s.count=(s.count||0)+1;s.totalAll=(s.totalAll||0)+1;if(s.vibe&&navigator.vibrate)navigator.vibrate(s.count%s.target===0?[50,40,90]:22);saveTesbihState(s);const c=document.getElementById("tesbihCountNum"),t=document.getElementById("tesbihTotalNum");if(c)c.textContent=s.count;if(t)t.textContent=s.totalAll;}
function resetTesbih(){const s=getTesbihState();s.count=0;saveTesbihState(s);openEsmaZikirHub("tesbih");}
function setTesbihTarget(v){const s=getTesbihState();s.target=+v||33;saveTesbihState(s);openEsmaZikirHub("tesbih");}
function toggleTesbihVibe(){const s=getTesbihState();s.vibe=!s.vibe;saveTesbihState(s);openEsmaZikirHub("tesbih");}
function loadEsmaByIdx(idx){if(!ESMA_DATA||!ESMA_DATA[idx])return;const e=ESMA_DATA[idx];loadZikirToTesbih("Yâ "+e.t,e.ar,99);}
function loadPresetByIdx(idx){const p=ZIKIR_PRESETSEOF
cd ~/riyazus-salihin && rm -f repair_live.py && cat << 'EOF' > fix1.py
import re
with open("index.html", "r", encoding="utf-8") as f: html = f.read()
html = re.sub(r'<script id="quranModuleScript">[\s\S]*?</script>\s*', '', html)
html = re.sub(r'<script id="esmaZikirScript">[\s\S]*?</script>\s*', '', html)
html = re.sub(r'<button id="quranQuickBtn"[^>]*>.*?</button>', '<button id="quranQuickBtn" onclick="openQuranHub(\'surahs\')" style="background:rgba(52,211,153,0.2);color:#6ee7b7;border:1px solid #10b981;padding:5px 10px;border-radius:8px;font-weight:600;cursor:pointer;">📖 Kur&#39;an-ı Kerim</button>', html)
html = re.sub(r'<button id="esmaZikirBtn"[^>]*>.*?</button>', '<button id="esmaZikirBtn" onclick="openEsmaZikirHub(\'esma\')" style="background:rgba(251,191,36,0.22);color:#fde68a;border:1px solid #f59e0b;padding:5px 10px;border-radius:8px;font-weight:600;cursor:pointer;">🤲 Esma &amp; Zikir</button>', html)

q_js = r"""<script id="quranModuleScript">
let QURAN_DATA=null,Q_TAB="surahs",Q_SURAH=1,Q_RECITER="ar.alafasy",Q_AUTOPLAY=false;
const TECVID_LESSONS=[
  {id:"izhar",title:"1. İzhâr (Açık Okuma)",rule:"Tenvin veya sakin nûn'dan (نْ) sonra boğaz harflerinden (ء ه ع ح غ خ) biri gelirse nûn sesi tutulmadan açık okunur.",ex:"مَنْ اٰمَنَ (Men âmene)",q:"İzhâr harfi hangisidir?",opts:["ع (Ayn)","ب (Be)","م (Mim)"],ans:0},
  {id:"idgam",title:"2. İdğâm (Katma)",rule:"Sakin nûn'dan sonra (ي م ن و) gelirse gunneli, (ل ر) gelirse gunnesiz katılır.",ex:"مَنْ يَقُولُ • مِنْ رَبِّهِمْ",q:"Gunnesiz idğâm harfi hangisidir?",opts:["ر (Ra)","ب (Be)","ت (Te)"],ans:0},
  {id:"iklab",title:"3. İklâb (Çevirme)",rule:"Sakin nûn'dan sonra 'ب' (Be) gelirse nûn sesi 'م' (Mim) sesine çevrilir.",ex:"مِنْ بَعْدِ (Mim-ba'di)",q:"İklâb harfi hangisidir?",opts:["ب (Be)","ق (Kaf)","ط (Tı)"],ans:0},
  {id:"ihfa",title:"4. İhfâ (Gizleme)",rule:"Sakin nûn'dan sonra 15 ihfâ harfinden biri gelirse nûn sesi genizde gizlenir.",ex:"اِنْ كُنْتُمْ (İn-küntüm)",q:"İhfâ harfi kaç tanedir?",opts:["15","6","4"],ans:0},
  {id:"kalkale",title:"5. Kalkale (Vurgulu Okuma)",rule:"(ق ط ب ج د) harfleri cezimli gelirse vurgulu titretilerek okunur.",ex:"قُلْ هُوَ اللّٰهُ اَحَدٌ",q:"Kalkale harfi hangisidir?",opts:["ق (Kaf)","س (Sin)","ل (Lam)"],ans:0}
];
function getQFavs(){try{return JSON.parse(localStorage.getItem("rs_quran_favs")||"[]");}catch(e){return[];}}
function toggleQFav(k){const f=getQFavs(),i=f.indexOf(k);i>-1?f.splice(i,1):f.push(k);localStorage.setItem("rs_quran_favs",JSON.stringify(f));openQuranHub(Q_TAB,Q_SURAH);}
function getHifzMap(){try{return JSON.parse(localStorage.getItem("rs_hifz_progress")||"{}");}catch(e){return{};}}
function cycleHifzState(n){const m=getHifzMap();m[n]=((m[n]||0)+1)%3;localStorage.setItem("rs_hifz_progress",JSON.stringify(m));openQuranHub("hifz");}
function checkTecvidQuiz(id,o,a){const el=document.getElementById("tq_"+id);if(el)el.innerHTML=o===a?'<span style="color:#34d399;font-weight:700;">✅ Doğru!</span>':'<span style="color:#f87171;">❌ Tekrar deneyin.</span>';}
async function ensureQuranData(){if(QURAN_DATA)return QURAN_DATA;const r=await fetch("data/quran.json?v="+Date.now());if(!r.ok)throw new Error("HTTP "+r.status);QURAN_DATA=await r.json();return QURAN_DATA;}
function playGlobalAyah(g,s,i){const au=document.getElementById("quranGlobalAudio");if(!au)return;au.src="https://cdn.islamic.network/quran/audio/128/"+Q_RECITER+"/"+g+".mp3";au.play().catch(()=>alert("Ses dosyası için internet bağlantısını kontrol edin."));const st=document.getElementById("qAudioNow");if(st)st.textContent="🔊 "+s+". Sure, "+(i+1)+". Ayet";au.onended=()=>{if(Q_AUTOPLAY&&QURAN_DATA){const sr=QURAN_DATA[s-1];if(sr&&sr.a[i+1])playGlobalAyah(sr.a[i+1][1],s,i+1);}};}
async function openQuranHub(tab,sNo){
  Q_TAB=tab||"surahs";if(sNo)Q_SURAH=sNo;
  const el=document.getElementById("hadisList")||document.body;
  const prevQ=(document.getElementById("qSurahFilter")?.value||document.getElementById("qAyahSearchInp")?.value||"");
  el.innerHTML='<div class="card" style="text-align:center;padding:16px;">⏳ Kur&#39;an-ı Kerim yükleniyor...</div>';
  el.scrollIntoView({behavior:"smooth",block:"start"});
  let qData;try{qData=await ensureQuranData();}catch(e){el.innerHTML='<div class="card" style="color:#f87171;">⚠️ Hata: '+e.message+'</div>';return;}
  const favs=getQFavs(),hifz=getHifzMap();let body="";
  if(Q_TAB==="surahs"){
    const qf=prevQ.toLowerCase(),list=qData.filter(s=>!qf||s.t.toLowerCase().includes(qf)||String(s.n)===qf);
    body=`<input id="qSurahFilter" value="${prevQ.replace(/"/g,"&quot;")}" oninput="openQuranHub('surahs')" placeholder="Sure ara (örn: Yâsîn, Kehf, 36)..." style="width:100%;padding:8px;margin-top:8px;border-radius:7px;background:rgba(0,0,0,0.35);color:inherit;border:1px solid rgba(255,255,255,0.2);"/><div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:6px;margin-top:8px;">${list.map(s=>`<div onclick="openQuranHub('read',${s.n})" style="cursor:pointer;padding:8px;border-radius:8px;background:rgba(255,255,255,0.04);border:1px solid rgba(255,255,255,0.09);display:flex;justify-content:space-between;align-items:center;"><div><strong style="font-size:0.83rem;color:#fcd34d;">${s.n}. ${s.t}</strong><div style="font-size:0.69rem;opacity:0.75;">${s.tp} • ${s.a.length} Ayet</div></div><div dir="rtl" style="font-size:1rem;color:#34d399;">${s.ar}</div></div>`).join("")}</div>`;
  }else if(Q_TAB==="read"){
    const sr=qData[Q_SURAH-1]||qData[0];
    body=`<div class="card" style="margin-top:8px;background:rgba(16,185,129,0.1);border:1px solid rgba(16,185,129,0.35);"><div style="display:flex;justify-content:space-between;align-items:center;"><strong style="color:#34d399;">${sr.n}. ${sr.t} Suresi</strong><div><button onclick="openQuranHub('read',${Math.max(1,sr.n-1)})">←</button> <button onclick="openQuranHub('read',${Math.min(114,sr.n+1)})">→</button></div></div><div style="display:flex;gap:5px;flex-wrap:wrap;align-items:center;margin-top:6px;"><select onchange="Q_RECITER=this.value"><option value="ar.alafasy">Mishary Alafasy</option><option value="ar.abdulbasitmurattal">Abdülbasit</option><option value="ar.husary">Husarî</option></select><button onclick="Q_AUTOPLAY=true;playGlobalAyah(${sr.a[0][1]},${sr.n},0)" style="background:#10b981;color:#052e16;border:none;padding:4px 9px;border-radius:6px;font-weight:700;">▶️ Dinle</button><span id="qAudioNow" style="font-size:0.72rem;"></span></div><audio id="quranGlobalAudio" controls style="width:100%;height:30px;margin-top:5px;"></audio></div><div style="display:flex;flex-direction:column;gap:7px;margin-top:8px;">${sr.a.map((ay,i)=>{const fk=sr.n+":"+ay[0],isF=favs.includes(fk);return`<div class="card" style="padding:9px;"><div style="display:flex;justify-content:space-between;"><span style="font-size:0.73rem;color:#60a5fa;">${sr.t} ${fk}</span><div><button onclick="Q_AUTOPLAY=false;playGlobalAyah(${ay[1]},${sr.n},${i})">🔊</button> <button onclick="toggleQFav('${fk}')" style="color:${isF?"#fbbf24":"inherit"};">${isF?"★":"☆"}</button></div></div><div dir="rtl" style="font-size:1.2rem;line-height:1.9;margin:6px 0;text-align:right;">${ay[2]}</div><div style="font-size:0.81rem;opacity:0.92;">${ay[3]}</div></div>`;}).join("")}</div>`;
  }else if(Q_TAB==="search"||Q_TAB==="favs"){
    const tm=prevQ.trim().toLowerCase(),ms=[];
    for(const sr of qData){for(const ay of sr.a){const fk=sr.n+":"+ay[0];if(Q_TAB==="favs"&&!favs.includes(fk))continue;if(Q_TAB==="search"&&(!tm||!ay[3].toLowerCase().includes(tm)))continue;ms.push({sr,ay,fk});if(ms.length>=50)break;}if(ms.length>=50)break;}
    body=`${Q_TAB==="search"?`<input id="qAyahSearchInp" value="${prevQ.replace(/"/g,"&quot;")}" oninput="openQuranHub('search')" placeholder="Ayet mealinde ara..." style="width:100%;padding:8px;margin-top:8px;border-radius:7px;background:rgba(0,0,0,0.35);color:inherit;border:1px solid rgba(255,255,255,0.2);"/>`:""}<div style="display:flex;flex-direction:column;gap:7px;margin-top:8px;">${ms.map(({sr,ay,fk})=>`<div class="card" style="padding:9px;"><div style="display:flex;justify-content:space-between;"><strong style="color:#fcd34d;font-size:0.79rem;">${sr.t} (${fk})</strong><button onclick="openQuranHub('read',${sr.n})">Git →</button></div><div dir="rtl" style="font-size:1.1rem;margin:5px 0;text-align:right;">${ay[2]}</div><div style="font-size:0.79rem;">${ay[3]}</div></div>`).join("")}</div>`;
  }else if(Q_TAB==="hifz"){
    body=`<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(145px,1fr));gap:6px;margin-top:8px;">${qData.map(s=>{const st=hifz[s.n]||0;return`<div onclick="cycleHifzState(${s.n})" style="cursor:pointer;padding:7px;border-radius:7px;background:rgba(255,255,255,0.04);border:1px solid rgba(255,255,255,0.1);font-size:0.77rem;">${st===2?"✅":(st===1?"🟡":"⬜")} <strong>${s.n}. ${s.t}</strong></div>`;}).join("")}</div>`;
  }else if(Q_TAB==="tecvid"){
    body=TECVID_LESSONS.map(ls=>`<div class="card" style="margin-top:8px;"><strong style="color:#fbbf24;">🎓 ${ls.title}</strong><div style="font-size:0.79rem;margin-top:4px;">${ls.rule}</div><div dir="rtl" style="margin-top:5px;padding:6px;background:rgba(0,0,0,0.28);color:#34d399;text-align:right;">${ls.ex}</div><div style="margin-top:6px;font-size:0.75rem;">${ls.q} ${ls.opts.map((op,oi)=>`<button onclick="checkTecvidQuiz('${ls.id}',${oi},${ls.ans})" style="margin-left:4px;padding:2px 7px;border-radius:5px;">${op}</button>`).join("")}<div id="tq_${ls.id}"></div></div></div>`).join("");
  }
  el.innerHTML=`<div class="card" style="border:1px solid #34d399;"><div class="card-head" style="display:flex;justify-content:space-between;align-items:center;"><strong style="color:#34d399;">📖 Kur&#39;an-ı Kerim (114 Sure)</strong><button onclick="location.reload()">← Ana Liste</button></div><div style="display:flex;gap:5px;flex-wrap:wrap;margin-top:8px;"><button onclick="openQuranHub('surahs')">📚 Sureler</button><button onclick="openQuranHub('read',${Q_SURAH})">📖 Oku & Dinle</button><button onclick="openQuranHub('search')">🔍 Ara</button><button onclick="openQuranHub('favs')">★ Favori (${favs.length})</button><button onclick="openQuranHub('hifz')">🧠 Hafızlık</button><button onclick="openQuranHub('tecvid')">🎓 Tecvid</button></div></div>${body}`;
  const inp=document.getElementById("qSurahFilter")||document.getElementById("qAyahSearchInp");if(inp){inp.focus();inp.setSelectionRange(inp.value.length,inp.value.length);}
}
</script>"""
html = html.replace("</body>", q_js + "\n</body>")
with open("index.html", "w", encoding="utf-8") as f: f.write(html)
print("PARCA 1 TAMAM: Kur'an-i Kerim onarildi.")
