/* Tylko dla podglądu w Claude (nie trafia na stronę): w podglądzie przeglądarka
   blokuje zwykłe pobieranie i drukowanie, więc PDF zapisujemy przez claude.use("downloads"),
   a „Drukuj / zapisz jako PDF” też pobiera PDF. */
(()=>{
  let dl;
  const getDl=()=>dl||(dl=(window.claude&&window.claude.use?window.claude.use('downloads'):Promise.resolve(null)).catch(()=>null));
  setTimeout(getDl,0);
  const zwykly=HTMLAnchorElement.prototype.click;
  HTMLAnchorElement.prototype.click=function(){
    if(!(this.download&&this.href.startsWith('blob:')))return zwykly.call(this);
    const a={href:this.href,name:this.download},el=this;
    (async()=>{
      const d=await getDl();
      if(!d)return zwykly.call(el);
      try{const blob=await fetch(a.href).then(r=>r.blob());await d.save({filename:a.name,data:blob});}
      catch(e){console.log('Zapis PDF:',e&&e.code||e);}
    })();
  };
  window.print=function(){
    const b=document.getElementById('analiza-pdf')||document.getElementById('needs-pdf');
    if(b&&!b.disabled)b.click();
  };
})();
