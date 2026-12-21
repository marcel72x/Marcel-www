/* Silnik analizy potrzeb: rysuje pytania z analiza-dane.js, zbiera odpowiedzi,
   przygotowuje e-mail do Marcela (mailto) albo PDF dla klienta. Nic nie wysyła sam. */
(() => {
  'use strict';
  const $ = id => document.getElementById(id);
  const root = $('analiza');
  const dane = globalThis.MgzAnalizy || {};
  const klucz = document.body.dataset.analiza;
  const analiza = dane[klucz];
  if (!root || !analiza) return;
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

  $('analiza-tytul').textContent=analiza.naglowek;
  $('analiza-wstep').textContent=analiza.wstep;
  document.title=analiza.naglowek+' | magikprzezz.pl';

  const wszystkie=[];
  for(const sekcja of analiza.sekcje){
    const fs=el('fieldset',{class:'needs-area-questions'},el('legend',{text:sekcja.tytul}));
    for(const p of sekcja.pytania){
      wszystkie.push(p);
      const labelId='p-'+p.id;
      const row=el('div',{class:'needs-q analiza-q analiza-'+p.typ});
      const text=el('p',{class:'needs-q-text',id:labelId,text:p.text});
      if(p.typ==='taknie'){
        row.setAttribute('role','radiogroup');row.setAttribute('aria-labelledby',labelId);
        row.append(text,el('div',{class:'needs-choices'},choice('radio',p.id,'Tak','Tak'),choice('radio',p.id,'Nie','Nie')));
      } else if(p.typ==='jeden'){
        row.setAttribute('role','radiogroup');row.setAttribute('aria-labelledby',labelId);
        row.append(text,el('div',{class:'needs-choices'},...p.opcje.map(o=>choice('radio',p.id,o,o))));
      } else if(p.typ==='wiele'){
        row.setAttribute('role','group');row.setAttribute('aria-labelledby',labelId);
        const box=el('div',{class:'needs-choices analiza-wiele'},...p.opcje.map(o=>choice('checkbox',p.id,o,o)));
        if(p.brak){const none=choice('checkbox',p.id,p.brak,p.brak);none.querySelector('input').dataset.brak='1';box.prepend(none);}
        row.append(text,box);
      } else {
        const input=el('input',{type:p.typ==='data'?'date':'text',id:'pole-'+p.id,name:p.id,class:'analiza-pole',autocomplete:'off'});
        if(p.placeholder)input.placeholder=p.placeholder;
        if(p.inputmode)input.inputMode=p.inputmode;
        row.append(el('label',{class:'needs-q-text',for:'pole-'+p.id,text:p.text}),input);
      }
      fs.append(row);
    }
    root.append(fs);
  }
  const uwagi=el('fieldset',{class:'needs-area-questions'},el('legend',{text:'Coś jeszcze?'}),
    el('label',{class:'needs-q-text',for:'analiza-uwagi',text:'Uwagi lub pytania (opcjonalnie)'}),
    el('textarea',{id:'analiza-uwagi',class:'analiza-pole',rows:'3',placeholder:'Nie wpisuj tu danych o zdrowiu.'}));
  root.append(uwagi);

  // „Nie, nic dodatkowego” odznacza resztę i odwrotnie.
  root.addEventListener('change',e=>{
    const t=e.target;
    if(t.type==='checkbox'&&t.checked){
      for(const other of root.querySelectorAll('input[name="'+t.name+'"]'))
        if(other!==t&&(t.dataset.brak||other.dataset.brak))other.checked=false;
    }
    postep();
  });
  const liczone=wszystkie.filter(p=>!p.opcjonalne);
  function odpowiedz(p){
    if(p.typ==='taknie'||p.typ==='jeden'){const c=root.querySelector('input[name="'+p.id+'"]:checked');return c?c.value:'';}
    if(p.typ==='wiele')return [...root.querySelectorAll('input[name="'+p.id+'"]:checked')].map(c=>c.value).join(', ');
    const v=root.querySelector('[name="'+p.id+'"]').value.trim();
    return p.typ==='data'&&v ? dateFmt.format(new Date(v+'T12:00')) : v;
  }
  function postep(){
    const ile=liczone.filter(p=>odpowiedz(p)).length;
    $('analiza-postep').textContent='Odpowiedzi: '+ile+' z '+liczone.length+'.';
  }
  postep();
  function zbierz(){
    const pozycje=[];
    for(const sekcja of analiza.sekcje)for(const p of sekcja.pytania){
      const v=odpowiedz(p);
      if(v||!p.opcjonalne)pozycje.push({sekcja:sekcja.tytul,pytanie:p.text,odp:v||'bez odpowiedzi'});
    }
    return {pozycje,uwagi:$('analiza-uwagi').value.trim(),data:dateFmt.format(new Date())};
  }

  // Dwie drogi na końcu: wysyłka do Marcela albo PDF dla siebie.
  const tryby={wyslij:$('analiza-panel-wyslij'),pobierz:$('analiza-panel-pobierz')};
  for(const b of document.querySelectorAll('[data-tryb]'))b.addEventListener('click',()=>{
    for(const [k,panel] of Object.entries(tryby)){
      const on=k===b.dataset.tryb;panel.hidden=!on;
      document.querySelector('[data-tryb="'+k+'"]').setAttribute('aria-expanded',String(on));
    }
    tryby[b.dataset.tryb].querySelector('input,button').focus();
  });

  function tekstWiadomosci(){
    const z=zbierz(), imie=$('analiza-imie').value.trim(), kontakt=$('analiza-kontakt').value.trim();
    const linie=[analiza.naglowek,'Data: '+z.data,''];
    if(imie)linie.push('Imię: '+imie);
    if(kontakt)linie.push('Kontakt: '+kontakt);
    if(imie||kontakt)linie.push('');
    let ostatnia='';
    for(const p of z.pozycje){
      if(p.sekcja!==ostatnia){linie.push('— '+p.sekcja+' —');ostatnia=p.sekcja;}
      linie.push(p.pytanie,'  → '+p.odp);
    }
    if(z.uwagi)linie.push('','Uwagi: '+z.uwagi);
    return linie.join('\n');
  }
  const status=$('analiza-status');
  $('analiza-mail').addEventListener('click',()=>{
    const zgoda=$('analiza-zgoda');
    if(!zgoda.checked){status.textContent='Zaznacz zgodę na kontakt, żebym mógł odpowiedzieć na Twoją wiadomość.';zgoda.focus();return;}
    const adres=String((globalThis.MAGIK_DANE||{}).email||'').trim();
    const temat=analiza.naglowek+' ze strony magikprzezz.pl';
    location.href='mailto:'+adres+'?subject='+encodeURIComponent(temat)+'&body='+encodeURIComponent(tekstWiadomosci());
    status.textContent='Otworzył się Twój program pocztowy z gotową wiadomością. Wystarczy kliknąć Wyślij. Jeśli nic się nie otworzyło, skopiuj odpowiedzi i wyślij je na '+adres+'.';
  });
  $('analiza-kopiuj').addEventListener('click',async ()=>{
    try{await navigator.clipboard.writeText(tekstWiadomosci());status.textContent='Skopiowano. Wklej odpowiedzi do wiadomości lub SMS-a.';}
    catch{status.textContent='Nie udało się skopiować. Pobierz PDF i wyślij go jako załącznik.';}
  });
  $('analiza-pdf').addEventListener('click',async ()=>{
    const button=$('analiza-pdf'), info=$('analiza-pdf-status');button.disabled=true;
    try{
      const z=zbierz();
      const pdf=await globalThis.MgzPdf({heading:analiza.naglowek,date:z.data,build:({block,section})=>{
        let ostatnia='';
        for(const p of z.pozycje){
          if(p.sekcja!==ostatnia){section(p.sekcja);ostatnia=p.sekcja;}
          block(p.pytanie,['Odpowiedź: '+p.odp]);
        }
        if(z.uwagi)block('Uwagi',[z.uwagi]);
      }});
      const url=URL.createObjectURL(pdf), a=document.createElement('a');
      a.href=url;a.download='magikprzezz-analiza-'+klucz+'.pdf';document.body.append(a);a.click();a.remove();
      setTimeout(()=>URL.revokeObjectURL(url),20000);
      info.textContent='PDF jest gotowy. Jeśli się nie pobrał, wybierz „Drukuj / zapisz jako PDF”.';
    }catch{info.textContent='Nie udało się przygotować pliku. Wybierz „Drukuj / zapisz jako PDF”.';}
    finally{button.disabled=false;}
  });
  $('analiza-drukuj').addEventListener('click',()=>window.print());
  $('analiza-wyczysc').addEventListener('click',()=>{
    for(const i of root.querySelectorAll('input')) if(i.type==='radio'||i.type==='checkbox')i.checked=false;else i.value='';
    $('analiza-uwagi').value='';postep();status.textContent='';
  });
})();
