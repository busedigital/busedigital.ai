/* Buse Digital: sağ altta tek iletişim butonu (WhatsApp). Eski Instagram, e-posta ve asistan butonlarını gizler. */
(function(){
  if(window.__bdWaFab)return;window.__bdWaFab=1;
  var en=/^\/en(\/|$)/.test(location.pathname);
  var msg=en?'Hello, I am writing from your website.':'Merhaba, web sitenizden yazıyorum.';
  var label=en?'Message on WhatsApp':'WhatsApp’tan yaz';
  var css='.bd-instagram-dm,.bdc-btn,.bdc-tip{display:none!important}'+
  '.bd-wa-fab{position:fixed;z-index:960;right:20px;bottom:20px;width:56px;height:56px;border-radius:50%;background:#25D366;color:#fff;display:flex;align-items:center;justify-content:center;box-shadow:0 6px 18px rgba(22,35,56,.22);text-decoration:none;transition:transform .15s,opacity .2s}.bd-wa-fab.is-away{opacity:0;pointer-events:none}'+
  '.bd-wa-fab:hover{transform:translateY(-2px)}.bd-wa-fab svg{width:30px;height:30px}'+
  '.bd-wa-fab span{position:absolute;right:66px;white-space:nowrap;background:#162338;color:#fff;font:600 13px/1 Inter,Arial,sans-serif;padding:9px 12px;border-radius:8px;opacity:0;visibility:hidden;transition:opacity .2s}'+
  '@media(hover:hover){.bd-wa-fab:hover span{opacity:1;visibility:visible}}'+
  '@media(max-width:768px){.bd-wa-fab{width:52px;height:52px;right:16px;bottom:16px}.bd-wa-fab svg{width:28px;height:28px}}'+
  'body:has(.analytics-consent-banner) .bd-wa-fab,body:has(#navigation.is-open) .bd-wa-fab,body:has(.bd-standalone-mobile[open]) .bd-wa-fab,body:has(dialog[open]) .bd-wa-fab{display:none!important}';
  function add(){
    if(document.querySelector('.bd-wa-fab'))return;
    var st=document.createElement('style');st.id='bd-wa-fab-css';st.textContent=css;document.head.appendChild(st);
    var a=document.createElement('a');a.className='bd-wa-fab';a.href='https://wa.me/905436427694?text='+encodeURIComponent(msg);a.target='_blank';a.rel='noopener';a.setAttribute('aria-label',label);
    a.innerHTML='<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12.04 2C6.58 2 2.13 6.45 2.13 11.91c0 1.75.46 3.45 1.32 4.95L2.05 22l5.25-1.38a9.9 9.9 0 0 0 4.74 1.21c5.46 0 9.91-4.45 9.91-9.91C21.95 6.45 17.5 2 12.04 2Zm5.8 14.1c-.24.68-1.42 1.3-1.96 1.35-.5.05-.97.23-3.27-.68-2.77-1.09-4.52-3.92-4.66-4.1-.13-.18-1.11-1.48-1.11-2.82s.7-2 .95-2.28c.25-.27.54-.34.72-.34h.52c.17 0 .39-.06.61.47.24.56.79 1.94.86 2.08.07.14.11.3.02.48-.09.18-.14.3-.27.46-.14.16-.29.36-.41.48-.14.14-.28.29-.12.56.16.27.71 1.17 1.52 1.9 1.05.94 1.93 1.23 2.2 1.37.27.14.43.11.59-.07.16-.18.68-.79.86-1.07.18-.27.36-.23.61-.14.25.09 1.59.75 1.86.89.27.14.45.2.52.32.07.11.07.66-.17 1.34Z"/></svg><span>'+label+'</span>';
    document.body.appendChild(a);
    // Buton, sayfadaki bir düğmenin üstüne gelince geçici olarak çekilir.
    var busy=false;
    function dodge(){busy=false;var r=a.getBoundingClientRect(),hit=false;
      if(r.width)document.querySelectorAll('.bd-sv-btn,.button,.bd-reel-all,.project-detail-btn,main button[type="submit"]').forEach(function(b){if(hit)return;var q=b.getBoundingClientRect();if(q.width&&q.left<r.right&&q.right>r.left&&q.top<r.bottom&&q.bottom>r.top)hit=true});
      a.classList.toggle('is-away',hit);if(hit)a.setAttribute('tabindex','-1');else a.removeAttribute('tabindex')}
    function sched(){if(!busy){busy=true;requestAnimationFrame(dodge)}}
    addEventListener('scroll',sched,{passive:true});addEventListener('resize',sched);addEventListener('load',sched);sched();
  }
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',add);else add();
})();
