(() => {
  'use strict';
  const byId = id=> document.getElementById(id);
  const survey=byId('kalkulator-potrzeb');
  const core=globalThis.MgzNeeds;
  if(!survey||!core) return;
  const result=byId('needs-result'), inquiry=byId('zapytanie'), themes=byId('needs-themes'), scenario=byId('needs-scenario'), status=byId('needs-status');
  const areaBox=byId('needs-areas'), questionBox=byId('needs-questions'), progress=byId('needs-progress'), empty=byId('needs-empty');
  const currencyDate=new Intl.DateTimeFormat('pl-PL',{year:'numeric',month:'long',day:'numeric'});
  const LABELS={need:'Dotyczy mnie',have:'Mam już polisę',no:'Nie'};
  let current=null;
  function make(tag,text,className){
    const node=document.createElement(tag);node.textContent=text;
    if(className)node.className=className;
    return node;
  }
  // Obszary jako przełączniki i pytania z trzema odpowiedziami, budowane z danych w needs-core.js.
  const areaButtons=new Map(), areaSections=new Map();
  for(const area of core.areas){
    const button=make('button','', 'needs-area');
    button.type='button';button.setAttribute('aria-pressed','false');button.dataset.area=area.id;
    button.append(make('strong',area.title),make('span',area.hint));
    areaBox.append(button);areaButtons.set(area.id,button);
    const section=make('fieldset','','needs-area-questions');
    section.id=area.id;section.hidden=true;
    section.append(make('legend',area.title));
    for(const question of area.questions){
      const row=make('div','','needs-q');
      row.setAttribute('role','radiogroup');
      const label=make('p',question.text,'needs-q-text');label.id='q-'+question.id;
      row.setAttribute('aria-labelledby',label.id);
      const choices=make('div','','needs-choices');
      for(const value of core.ANSWERS){
        const choice=make('label','','needs-choice needs-choice-'+value);
        const input=document.createElement('input');
        input.type='radio';input.name=question.id;input.value=value;
        choice.append(input,make('span',LABELS[value]));
        choices.append(choice);
      }
      row.append(label,choices);section.append(row);
    }
    questionBox.append(section);areaSections.set(area.id,section);
  }
  function setArea(id,on){
    const button=areaButtons.get(id), section=areaSections.get(id);
    if(!button)return;
    button.setAttribute('aria-pressed',String(on));section.hidden=!on;
    updateProgress();
  }
  function visibleQuestions(){
    return core.areas.filter(a=>!areaSections.get(a.id).hidden).flatMap(a=>a.questions);
  }
  function updateProgress(){
    const list=visibleQuestions();
    empty.hidden=list.length>0;
    const answered=list.filter(q=>survey.querySelector('input[name="'+q.id+'"]:checked')).length;
    progress.textContent=list.length ? 'Odpowiedzi: '+answered+' z '+list.length+'.' : '';
  }
  function hideResult() {
    current=null;
    result.hidden=true;
    if(inquiry)inquiry.hidden=true;
    if(inquiry)inquiry.dispatchEvent(new Event('magik:reset-choice'));
    themes.replaceChildren();
    scenario.replaceChildren();
    status.textContent='';
  }
  function answers(){
    const out={};
    for(const question of visibleQuestions()){
      const checked=survey.querySelector('input[name="'+question.id+'"]:checked');
      if(checked)out[question.id]=checked.value;
    }
    return out;
  }
  function list(heading,intro,items,prefix){
    const group=make('section','','needs-theme-group');
    group.append(make('h3',heading,'needs-theme-heading'),make('p',intro,'needs-hint'));
    let lastArea='';
    for(const theme of items){
      if(theme.area!==lastArea){group.append(make('p',theme.area,'needs-theme-area'));lastArea=theme.area;}
      const item=make('article','','needs-theme');
      item.append(make('h4',theme.title),make('p',theme.what),make('p',prefix+theme.ask));
      group.append(item);
    }
    themes.append(group);
  }
  function compute() {
    hideResult();
    const value=core.assess(answers(),byId('needs-cost').value,byId('needs-reserve').value,Number(byId('needs-months').value));
    current={...value,date:currencyDate.format(new Date())};
    byId('needs-generated').textContent='Opracowano lokalnie: '+current.date;
    if(value.scenario) {
      const item=make('div','','needs-scenario');
      item.append(make('h3','Scenariusz: '+value.scenario.months+' mies. bez dochodu'),make('p','Kwota do pokrycia z dodatkowych źródeł: '+value.scenario.format+'.'),make('p',value.scenario.explanation));
      scenario.append(item);
    }
    if(!value.need.length&&!value.have.length)themes.append(make('p','Nie wskazano żadnego tematu. To nie oznacza, że nie potrzebujesz ochrony. Możesz wrócić do pytań; na początek spisz zobowiązania i posiadane umowy.'));
    if(value.need.length)list('Do omówienia ('+value.need.length+')','Tematy, które Cię dotyczą, a nie masz jeszcze na nie polisy.',value.need,'Przed rozmową przygotuj: ');
    if(value.have.length)list('Do przeglądu ('+value.have.length+')','Tu masz już polisę. Warto sprawdzić, czy nadal pasuje do Twojej sytuacji.',value.have,'Przy przeglądzie sprawdź: ');
    result.hidden=false;
    if(inquiry)inquiry.hidden=false;
    byId('needs-result-heading').focus();
  }
  areaBox.addEventListener('click',event=>{
    const button=event.target.closest('.needs-area');
    if(button)setArea(button.dataset.area,button.getAttribute('aria-pressed')!=='true');
  });
  byId('needs-all').addEventListener('click',()=>{for(const id of areaButtons.keys())setArea(id,true);});
  byId('needs-compute').addEventListener('click',compute);
  survey.addEventListener('change',()=> {updateProgress();if(current)hideResult();});
  byId('needs-reset').addEventListener('click',()=>{
    for(const field of survey.querySelectorAll('input[type="radio"]')) field.checked=false;
    for(const field of survey.querySelectorAll('select')) field.selectedIndex=0;
    for(const id of areaButtons.keys())setArea(id,false);
    hideResult();
    areaBox.querySelector('button').focus();
  });
  // Link ze strony głównej (np. kalkulator/#dom) od razu otwiera ten obszar.
  function fromHash(){
    const id=decodeURIComponent(location.hash.slice(1));
    if(!areaButtons.has(id))return;
    setArea(id,true);
    areaSections.get(id).scrollIntoView({block:'start'});
  }
  window.addEventListener('hashchange',fromHash);
  fromHash();
  updateProgress();
  byId('needs-print').addEventListener('click',()=> {if(current)window.print();});
  byId('needs-pdf').addEventListener('click',async ()=>{
    if(!current)return;
    const button=byId('needs-pdf'), resultToExport=current;button.disabled=true;
    try {
      const pdf=await globalThis.MgzNeedsPdf(resultToExport,core.disclaimer);
      if(current!==resultToExport)return;
      const url=URL.createObjectURL(pdf);
      const a=document.createElement('a');a.href=url;a.download='magikprzezz-mapa-potrzeb.pdf';document.body.append(a);a.click();a.remove();
      window.setTimeout(()=> URL.revokeObjectURL(url),20000);
      status.textContent='Plik PDF jest gotowy. Jeśli przeglądarka go nie pobrała, wybierz „Drukuj / zapisz jako PDF”.';
    } catch {status.textContent='Nie udało się przygotować pliku. Wybierz „Drukuj / zapisz jako PDF”.';}
    finally{button.disabled=false;}
  });
})();
