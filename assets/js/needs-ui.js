(() => {
  'use strict';
  const byId = id=> document.getElementById(id);
  const survey=byId('kalkulator-potrzeb');
  if(!survey||!globalThis.MgzNeeds) return;
  const result=byId('needs-result'), inquiry=byId('zapytanie'), themes=byId('needs-themes'), scenario=byId('needs-scenario'), status=byId('needs-status');
  const currencyDate=new Intl.DateTimeFormat('pl-PL',{year:'numeric',month:'long',day:'numeric'});
  let current=null;
  function make(tag,text,className){
    const node=document.createElement(tag);node.textContent=text;
    if(className)node.className=className;
    return node;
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
  function compute() {
    hideResult();
    const flags=[...survey.querySelectorAll('input[type="checkbox"]:checked')].map(e=>e.value);
    const value=globalThis.MgzNeeds.assess(flags,byId('needs-cost').value,byId('needs-reserve').value,Number(byId('needs-months').value));
    current={...value,date:currencyDate.format(new Date())};
    byId('needs-generated').textContent='Opracowano lokalnie: '+current.date;
    if(value.scenario) {
      const item=make('div','','needs-scenario');
      item.append(make('h3','Scenariusz: '+value.scenario.months+' mies. bez dochodu'),make('p','Kwota do pokrycia z dodatkowych źródeł: '+value.scenario.format+'.'),make('p',value.scenario.explanation));
      scenario.append(item);
    }
    if(!value.themes.length)themes.append(make('p','Nie wskazano żadnego obszaru. To nie oznacza, że nie potrzebujesz ochrony. Możesz wrócić do pytań; na początek spisz zobowiązania i posiadane umowy.'));
    for(const theme of value.themes){
      const item=make('article','','needs-theme');
      item.append(make('h3',theme.title),make('p',theme.what),make('p','Przed rozmową sprawdź: '+theme.ask));
      themes.append(item);
    }
    result.hidden=false;
    if(inquiry)inquiry.hidden=false;
    byId('needs-result-heading').focus();
  }
  byId('needs-compute').addEventListener('click',compute);
  survey.addEventListener('change',()=> {if(current)hideResult();});
  byId('needs-reset').addEventListener('click',()=>{
    for(const field of survey.querySelectorAll('input[type="checkbox"]')) field.checked=false;
    for(const field of survey.querySelectorAll('select')) field.selectedIndex=0;
    hideResult();
    survey.querySelector('input').focus();
  });
  byId('needs-print').addEventListener('click',()=> {if(current)window.print();});
  byId('needs-pdf').addEventListener('click',async ()=>{
    if(!current)return;
    const button=byId('needs-pdf'), resultToExport=current;button.disabled=true;
    try {
      const pdf=await globalThis.MgzNeedsPdf(resultToExport,globalThis.MgzNeeds.disclaimer);
      if(current!==resultToExport)return;
      const url=URL.createObjectURL(pdf);
      const a=document.createElement('a');a.href=url;a.download='Magik-przez-Z-mapa-potrzeb.pdf';document.body.append(a);a.click();a.remove();
      window.setTimeout(()=> URL.revokeObjectURL(url),20000);
      status.textContent='Plik PDF jest gotowy. Jeśli przeglądarka go nie pobrała, wybierz „Drukuj / zapisz jako PDF”.';
    } catch {status.textContent='Nie udało się przygotować pliku. Wybierz „Drukuj / zapisz jako PDF”.';}
    finally{button.disabled=false;}
  });
})();
