/* Buse Digital — aylık bülten kaydı (mevcut iletişim formu altyapısı FormSubmit üzerinden info@ adresine iletilir) */
(function () {
  function init(form) {
    if (form.dataset.ready) return; form.dataset.ready = '1';
    var msg = form.querySelector('.bd-nl-msg');
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var email = form.querySelector('input[type=email]'), ok = form.querySelector('input[type=checkbox]');
      if (!email.value || !email.checkValidity()) { msg.textContent = 'Lütfen geçerli bir e-posta adresi yazın.'; return; }
      if (!ok.checked) { msg.textContent = 'Devam etmek için onay kutusunu işaretleyin.'; return; }
      if (form.querySelector('input[name=_honey]').value) return;
      var btn = form.querySelector('button'); btn.disabled = true; msg.textContent = 'Gönderiliyor…';
      fetch('https://formsubmit.co/ajax/info@busedigitalstudio.com', {
        method: 'POST', headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' },
        body: JSON.stringify({ email: email.value, _subject: 'Bülten kaydı — Buse Digital', kaynak: location.pathname, onay: 'KVKK aydınlatma metnini okudum, aylık bülten için e-posta almayı kabul ediyorum.', _template: 'table' })
      }).then(function (r) { if (!r.ok) throw new Error(); msg.textContent = 'Teşekkürler! Kaydınız alındı.'; form.reset(); })
        .catch(function () { msg.textContent = 'Şu an gönderilemedi. info@busedigitalstudio.com adresine yazabilirsiniz.'; })
        .finally(function () { btn.disabled = false; });
    });
  }
  function scan() { document.querySelectorAll('form.bd-nl-form').forEach(init); }
  if (document.readyState !== 'loading') scan(); else document.addEventListener('DOMContentLoaded', scan);
})();
