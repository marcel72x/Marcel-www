/* Silnik analizy potrzeb: rysuje pytania z analiza-dane.js, zbiera odpowiedzi
   i robi z nich PDF dla klienta. Nic nie zapisuje ani nie wysyła: odpowiedzi zostają u klienta.
   Strona z data-analiza="auto" (itd.) pokazuje jedną analizę.
   Strona z data-analiza="mapa" (Mapa potrzeb) pokazuje najpierw wybór obszarów, a potem pytania z wybranych. */
(() => {
  'use strict';
  const $ = id => document.getElementById(id);
  const root = $('analiza');
  const dane = globalThis.MgzAnalizy || {};
  const klucz = document.body.dataset.analiza;
  const mapa = klucz === 'mapa';
  const KOLEJNOSC = ['zycie','dom','auto','podroze','firma','oc-zawodowe'];
  const obszary = mapa ? KOLEJNOSC.filter(k=>dane[k]) : (dane[klucz] ? [klucz] : []);
  if (!root || !obszary.length) return;
  const dateFmt = new Intl.DateTimeFormat('pl-PL',{year:'numeric',month:'long',day:'numeric'});

  function el(tag, attrs={}, ...kids){
    const node=document.createElement(tag);
    for(const [k,v] of Object.entries(attrs)){
      if(k==='class')node.className=v;else if(k==='text')node.textContent=v;else node.setAttribute(k,v);
    }
    node.append(...kids);
    return node;
  }
  function choice(type,name,value,label){
    return el('label',{class:'needs-choice'},el('input',{type,name,value}),el('span',{text:label}));
  }

  if(!mapa){
    const a=dane[klucz];
    $('analiza-tytul').textContent=a.naglowek;
    $('analiza-wstep').textContent=a.wstep;
    document.title=a.naglowek+' | magikprzezz.pl';
  }

  // Każde pole ma nazwę z kluczem obszaru, bo kilka analiz ma to samo pytanie (np. o mniejszy zakres).
  const pola=[];            // {obszar, sekcja, p, name}
  const bloki=new Map();    // obszar -> element z jego pytaniami
  for(const k of obszary){
    const a=dane[k];
    const blok=el('div',{class:'analiza-obszar',id:k});
    if(mapa){blok.hidden=true;blok.append(el('h3',{class:'analiza-obszar-tytul',text:a.tytul}));}
    for(const sekcja of a.sekcje){
      const fs=el('fieldset',{class:'needs-area-questions'},el('legend',{text:sekcja.tytul}));
      for(const p of sekcja.pytania){
        const name=k+'__'+p.id, labelId='p-'+name;
        pola.push({obszar:k,sekcja:sekcja.tytul,p,name});
        const row=el('div',{class:'needs-q analiza-q analiza-'+p.typ});
        const text=el('p',{class:'needs-q-text',id:labelId,text:p.text});
        if(p.typ==='taknie'||p.typ==='jeden'){
          row.setAttribute('role','radiogroup');row.setAttribute('aria-labelledby',labelId);
          const opcje=p.typ==='taknie'?['Tak','Nie']:p.opcje;
          row.append(text,el('div',{class:'needs-choices'},...opcje.map(o=>choice('radio',name,o,o))));
        } else if(p.typ==='wiele'){
          row.setAttribute('role','group');row.setAttribute('aria-labelledby',labelId);
          const box=el('div',{class:'needs-choices analiza-wiele'},...p.opcje.map(o=>choice('checkbox',name,o,o)));
          if(p.brak){const none=choice('checkbox',name,p.brak,p.brak);none.querySelector('input').dataset.brak='1';box.prepend(none);}
          row.append(text,box);
        } else {
          const input=el('input',{type:p.typ==='data'?'date':'text',id:'pole-'+name,name,class:'analiza-pole',autocomplete:'off'});
          if(p.placeholder)input.placeholder=p.placeholder;
          if(p.inputmode)input.inputMode=p.inputmode;
          row.append(el('label',{class:'needs-q-text',for:'pole-'+name,text:p.text}),input);
        }
        fs.append(row);
      }
      blok.append(fs);
    }
    root.append(blok);bloki.set(k,blok);
  }
  const uwagi=el('fieldset',{class:'needs-area-questions'},el('legend',{text:'Coś jeszcze?'}),
    el('label',{class:'needs-q-text',for:'analiza-uwagi',text:'Uwagi lub pytania (opcjonalnie)'}),
    el('textarea',{id:'analiza-uwagi',class:'analiza-pole',rows:'3',placeholder:'Nie wpisuj tu danych o zdrowiu.'}));
  root.append(uwagi);

  // Mapa potrzeb: przełączniki obszarów.
  const przyciski=new Map(), boxObszary=$('analiza-obszary');
  function ustaw(k,on){
    const b=przyciski.get(k);if(!b)return;
    b.setAttribute('aria-pressed',String(on));bloki.get(k).hidden=!on;
    postep();
  }
  if(mapa&&boxObszary){
    for(const k of obszary){
      const a=dane[k];
      const b=el('button',{type:'button',class:'needs-area','aria-pressed':'false','data-obszar':k},el('strong',{text:a.tytul}),el('span',{text:a.opis||''}));
      boxObszary.append(b);przyciski.set(k,b);
    }
    boxObszary.addEventListener('click',e=>{const b=e.target.closest('.needs-area');if(b)ustaw(b.dataset.obszar,b.getAttribute('aria-pressed')!=='true');});
    $('analiza-wszystkie')?.addEventListener('click',()=>{for(const k of obszary)ustaw(k,true);});
    const zHash=()=>{const k=decodeURIComponent(location.hash.slice(1));if(przyciski.has(k)){ustaw(k,true);bloki.get(k).scrollIntoView({block:'start'});}};
    addEventListener('hashchange',zHash);zHash();
  }
  const widoczne=()=>pola.filter(f=>!bloki.get(f.obszar).hidden);

  // „Nie, nic dodatkowego” odznacza resztę i odwrotnie.
  root.addEventListener('change',e=>{
    const t=e.target;
    if(t.type==='checkbox'&&t.checked){
      for(const other of root.querySelectorAll('input[name="'+t.name+'"]'))
        if(other!==t&&(t.dataset.brak||other.dataset.brak))other.checked=false;
    }
    postep();
  });
  function odpowiedz(f){
    const p=f.p;
    if(p.typ==='taknie'||p.typ==='jeden'){const c=root.querySelector('input[name="'+f.name+'"]:checked');return c?c.value:'';}
    if(p.typ==='wiele')return [...root.querySelectorAll('input[name="'+f.name+'"]:checked')].map(c=>c.value).join(', ');
    const v=root.querySelector('[name="'+f.name+'"]').value.trim();
    return p.typ==='data'&&v ? dateFmt.format(new Date(v+'T12:00')) : v;
  }
  function postep(){
    const liczone=widoczne().filter(f=>!f.p.opcjonalne);
    const pusto=$('analiza-pusto');
    if(pusto)pusto.hidden=liczone.length>0;
    const ile=liczone.filter(f=>odpowiedz(f)).length;
    $('analiza-postep').textContent=liczone.length?'Odpowiedzi: '+ile+' z '+liczone.length+'.':'';
  }
  postep();
  function zbierz(){
    const pozycje=[];
    for(const f of widoczne()){
      const v=odpowiedz(f);
      const sekcja=mapa?dane[f.obszar].tytul+': '+f.sekcja:f.sekcja;
      if(v||!f.p.opcjonalne)pozycje.push({sekcja,pytanie:f.p.text,odp:v||'bez odpowiedzi'});
    }
    return {pozycje,uwagi:$('analiza-uwagi').value.trim(),data:dateFmt.format(new Date())};
  }

  $('analiza-pdf').addEventListener('click',async ()=>{
    const button=$('analiza-pdf'), info=$('analiza-pdf-status');
    const z=zbierz();
    if(!z.pozycje.length){info.textContent=mapa?'Najpierw wybierz przynajmniej jeden obszar.':'Brak odpowiedzi do zapisania.';return;}
    button.disabled=true;
    try{
      const naglowek=mapa?'Mapa potrzeb ubezpieczeniowych':dane[klucz].naglowek;
      const pdf=await globalThis.MgzPdf({heading:naglowek,date:z.data,build:({block,section})=>{
        let ostatnia='';
        for(const p of z.pozycje){
          if(p.sekcja!==ostatnia){section(p.sekcja);ostatnia=p.sekcja;}
          block(p.pytanie,['Odpowiedź: '+p.odp]);
        }
        if(z.uwagi)block('Uwagi',[z.uwagi]);
      }});
      const url=URL.createObjectURL(pdf), a=document.createElement('a');
      a.href=url;a.download='magikprzezz-'+(mapa?'mapa-potrzeb':'analiza-'+klucz)+'.pdf';document.body.append(a);a.click();a.remove();
      setTimeout(()=>URL.revokeObjectURL(url),20000);
      info.textContent='PDF jest gotowy. Jeśli się nie pobrał, wybierz „Drukuj / zapisz jako PDF”.';
    }catch{info.textContent='Nie udało się przygotować pliku. Wybierz „Drukuj / zapisz jako PDF”.';}
    finally{button.disabled=false;}
  });
  $('analiza-drukuj').addEventListener('click',()=>window.print());
  $('analiza-wyczysc').addEventListener('click',()=>{
    for(const i of root.querySelectorAll('input')) if(i.type==='radio'||i.type==='checkbox')i.checked=false;else i.value='';
    $('analiza-uwagi').value='';
    if(mapa)for(const k of obszary)ustaw(k,false);
    postep();$('analiza-pdf-status').textContent='';
  });
})();
