(function(){
  // Mapa sob demanda
  document.querySelectorAll('.map').forEach(function(m){
    var b=m.querySelector('button'); if(!b) return;
    b.addEventListener('click',function(){
      m.innerHTML='<iframe loading="lazy" title="Mapa" src="https://www.google.com/maps?q='+encodeURIComponent(m.dataset.q)+'&output=embed"></iframe>';
    });
  });

  // Aberto ou fechado agora (horario de Brasilia)
  function agora(){var d=new Date(new Date().toLocaleString('en-US',{timeZone:'America/Sao_Paulo'}));return d;}
  function aberto(){var d=agora(),h=d.getHours()+d.getMinutes()/60,w=d.getDay();
    if(w>=1&&w<=5) return h>=8&&h<19; if(w===6) return h>=8&&h<12; return false;}
  var st=document.getElementById('status');
  if(st){var on=aberto();st.className='status '+(on?'on':'off');
    st.textContent=on?'Clínica aberta agora: mande mensagem para triagem.':'Clínica fechada agora: deixe seu pedido abaixo, respondemos na abertura.';}

  // Formularios viram mensagem de WhatsApp (nada e guardado)
  var sel={dia:null,hora:null};
  document.querySelectorAll('form.form').forEach(function(f){
    f.addEventListener('submit',function(e){
      e.preventDefault();
      var nome=f.nome.value.trim(), tel=f.tel.value.trim(), txt;
      if(f.dataset.kind==='agenda'){
        if(!sel.dia||!sel.hora){document.getElementById('pick').textContent='Escolha um dia e um horário antes de confirmar.';return;}
        var tr=document.getElementById('s-trat').value;
        txt='Olá! Quero agendar pelo site.\nNome: '+nome+'\nWhatsApp: '+tel+'\nTratamento: '+tr+'\nHorário: '+sel.dia+' às '+sel.hora;
      } else {
        txt='Pedido de urgência pelo site.\nNome: '+nome+'\nWhatsApp: '+tel+'\nO que sinto: '+f.msg.value.trim();
      }
      f.querySelector('.ok').hidden=false;
      window.open('https://wa.me/'+f.dataset.wa+'?text='+encodeURIComponent(txt),'_blank','noopener');
    });
  });

  // Agenda simulada
  var days=document.getElementById('days'); if(!days) return;
  var slots=document.getElementById('slots'), pick=document.getElementById('pick');
  var nomes=['Dom','Seg','Ter','Qua','Qui','Sex','Sáb'];
  var base=agora(); var lista=[];
  for(var i=1;lista.length<10&&i<20;i++){var d=new Date(base);d.setDate(base.getDate()+i);if(d.getDay()!==0) lista.push(d);}
  function horas(d){var fim=d.getDay()===6?12:19,out=[];for(var h=8;h<fim;h++){out.push(h+':00');out.push(h+':30');}return out;}
  function ocupado(d,i){return ((d.getDate()*7+i*13)%5)===0;} // simulacao deterministica
  function marcar(c,btn){c.querySelectorAll('button').forEach(function(b){b.setAttribute('aria-selected','false')});btn.setAttribute('aria-selected','true');}
  function atualiza(){pick.textContent=sel.dia&&sel.hora?'Escolhido: '+sel.dia+' às '+sel.hora:'Escolha um dia e um horário.';}
  lista.forEach(function(d,idx){
    var b=document.createElement('button');b.type='button';b.setAttribute('role','option');b.setAttribute('aria-selected','false');
    var rot=('0'+d.getDate()).slice(-2)+'/'+('0'+(d.getMonth()+1)).slice(-2);
    b.innerHTML='<small>'+nomes[d.getDay()]+'</small><b>'+rot+'</b>';
    b.onclick=function(){marcar(days,b);sel.dia=nomes[d.getDay()]+' '+rot;sel.hora=null;slots.innerHTML='';
      horas(d).forEach(function(h,i){var s=document.createElement('button');s.type='button';s.textContent=h;s.setAttribute('role','option');s.setAttribute('aria-selected','false');
        if(ocupado(d,i)){s.disabled=true;s.title='Ocupado';}
        s.onclick=function(){marcar(slots,s);sel.hora=h;atualiza();};slots.appendChild(s);});atualiza();};
    days.appendChild(b); if(idx===0) b.click();
  });
})();
