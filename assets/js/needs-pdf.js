(() => {
  'use strict';
  const PW=1190, PH=1684, M=105, BOTTOM=PH-109;
  const encoder=new TextEncoder();
  const encode=s=>encoder.encode(s);
  function pdfFromImages(images) {
    const chunks=[], offsets=[0];let cursor=0;
    function put(x){const bytes=typeof x==='string'?encode(x):x;chunks.push(bytes);cursor+=bytes.length;}
    function obj(n,body,bytes){offsets[n]=cursor;put(n+' 0 obj\n'+body);if(bytes){put('\nstream\n');put(bytes);put('\nendstream');}put('\nendobj\n');}
    put('%PDF-1.4\n%\u00e2\u00e3\u00cf\u00d3\n');
    obj(1,'<< /Type /Catalog /Pages 2 0 R /Lang (pl-PL) >>');
    obj(2,'<< /Type /Pages /Count '+images.length+' /Kids ['+images.map((_,i)=>(3+3*i)+' 0 R').join(' ')+'] >>');
    images.forEach((img,i)=>{
      const p=3+3*i;
      obj(p,'<< /Type /Page /Parent 2 0 R /MediaBox [0 0 595 842] /Resources << /XObject << /Pg '+(p+1)+' 0 R >> >> /Contents '+(p+2)+' 0 R >>');
      obj(p+1,'<< /Type /XObject /Subtype /Image /Width '+PW+' /Height '+PH+' /ColorSpace /DeviceRGB /BitsPerComponent 8 /Filter /DCTDecode /Length '+img.length+' >>',img);
      const draw=encode('q\n595 0 0 842 0 0 cm\n/Pg Do\nQ');
      obj(p+2,'<< /Length '+draw.length+' >>',draw);
    });
    const xref=cursor;
    put('xref\n0 '+offsets.length+'\n0000000000 65535 f \n');
    for(let i=1;i<offsets.length;i++)put(String(offsets[i]).padStart(10,'0')+' 00000 n \n');
    put('trailer\n<< /Size '+offsets.length+' /Root 1 0 R >>\nstartxref\n'+xref+'\n%%EOF\n');
    return new Blob(chunks,{type:'application/pdf'});
  }
  // opts: {heading, date, build(api)} – api.block(title, paragraphs), api.section(heading, intro)
  async function render(opts){
    const canvases=[];let ctx,y;
    function font(weight,size){ctx.font=weight+' '+size+'px Arial, sans-serif';}
    function lines(text,size,weight,width=PW-2*M){
      font(weight,size);
      const out=[];
      let line='';
      for(const token of text.trim().split(/\s+/)){
        const candidate=line?line+' '+token:token;
        if(line&&ctx.measureText(candidate).width>width){out.push(line);line=token;}
        else line=candidate;
      }
      if(line)out.push(line);
      return out;
    }
    function write(text,size,weight,leading,color){
      const wrapped=lines(text,size,weight);
      ctx.fillStyle=color;font(weight,size);
      for(const ln of wrapped){ctx.fillText(ln,M,y);y+=leading;}
    }
    function page(){
      const canvas=document.createElement('canvas');canvas.width=PW;canvas.height=PH;
      canvases.push(canvas);ctx=canvas.getContext('2d',{alpha:false});
      ctx.fillStyle='#fff';ctx.fillRect(0,0,PW,PH);ctx.textBaseline='top';
      y=M;
      write('magikprzezz.pl / narzędzie edukacyjne',25,700,40,'#1d64c2');
      write(opts.heading,47,700,66,'#161b20');
      write('Opracowano lokalnie: '+opts.date,27,400,41,'#4e5960');
      ctx.fillStyle='#b7cde8';ctx.fillRect(M,y,PW-2*M,3);y+=24;
    }
    function block(title, paragraphs){
      const height=lines(title,32,700).length*40+paragraphs.reduce((sum,p)=>sum+lines(p,27,400).length*36+9,0)+18;
      if(y+height>BOTTOM)page();
      write(title,32,700,40,'#121b1e');
      for(const p of paragraphs){write(p,27,400,36,'#252d33');y+=9;}
      y+=18;
    }
    function section(heading,intro){
      if(y+200>BOTTOM)page();
      write(heading,38,700,50,'#1d64c2');if(intro)write(intro,27,400,36,'#4e5960');y+=18;
    }
    page();
    opts.build({block,section});
    const dane=globalThis.MAGIK_DANE||{}, kontakt=[];
    if(String(dane.telefon||'').trim())kontakt.push('Telefon: '+dane.telefon.trim());
    if(String(dane.email||'').trim())kontakt.push('E-mail: '+dane.email.trim());
    if(kontakt.length)block('Chcesz omówić podsumowanie?',['Zabierz ten PDF na rozmowę. '+(dane.imieNazwisko||'magikprzezz.pl')+', '+kontakt.join(', ')+'.']);
    const imgs=[];
    for(const [i,canvas] of canvases.entries()){
      ctx=canvas.getContext('2d');ctx.fillStyle='#b7cde8';ctx.fillRect(M,PH-100,PW-2*M,2);
      ctx.fillStyle='#4e5960';ctx.font='400 25px Arial, sans-serif';ctx.textBaseline='top';
      ctx.fillText('magikprzezz.pl / '+(i+1)+' z '+canvases.length,M,PH-79);
      const jpeg=await new Promise((resolve,reject)=>canvas.toBlob(b=>b?resolve(b):reject(Error('Brak podglądu')), 'image/jpeg',.8));
      imgs.push(new Uint8Array(await jpeg.arrayBuffer()));
    }
    return pdfFromImages(imgs);
  }
  function create(result, disclaimer){
    return render({heading:'Mapa potrzeb ubezpieczeniowych',date:result.date,build:({block,section})=>{
      block('Jak czytać podsumowanie',[disclaimer]);
      if(result.scenario)block('Scenariusz: '+result.scenario.months+' mies. bez dochodu',['Kwota do pokrycia z dodatkowych źródeł: '+result.scenario.format+'.',result.scenario.explanation]);
      if(!result.need.length&&!result.have.length)block('Nie wskazano żadnego tematu',['To nie oznacza, że nie potrzebujesz ochrony. Na początek spisz zobowiązania i posiadane umowy.']);
      function group(heading,intro,items,prefix){
        if(!items.length)return;
        section(heading,intro);
        for(const theme of items)block(theme.title,[theme.area,theme.what,prefix+theme.ask]);
      }
      group('Do omówienia ('+result.need.length+')','Tematy, które Cię dotyczą, a nie masz jeszcze na nie polisy.',result.need,'Przed rozmową przygotuj: ');
      group('Do przeglądu ('+result.have.length+')','Tu masz już polisę. Warto sprawdzić, czy nadal pasuje.',result.have,'Przy przeglądzie sprawdź: ');
    }});
  }
  globalThis.MgzNeedsPdf=create;
  globalThis.MgzPdf=render;
})();
