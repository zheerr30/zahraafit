/* Zahraafit: show HTML sections when Salla's renderer fails (old iPhones, blocked scripts) */
(function(){
  function els(){ return document.querySelectorAll('salla-custom-component[component-name="html-content"]'); }
  function render(){
    var L = els();
    for (var i = 0; i < L.length; i++) {
      var el = L[i]; if (el.__zfFb) continue; el.__zfFb = 1;
      var cfg; try { cfg = JSON.parse(el.getAttribute('config')); } catch (e) { continue; }
      if (!cfg || !cfg.code) continue;
      var box = document.createElement('div'); box.className = 's-block s-block-html-content';
      box.innerHTML = cfg.code;
      el.parentNode.replaceChild(box, el);
    }
  }
  var modern = window.HTMLScriptElement && HTMLScriptElement.supports && HTMLScriptElement.supports('importmap');
  if (!modern) {
    if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', render); else render();
    return;
  }
  function watch(){
    var t0 = Date.now();
    (function chk(){
      if (!els().length) return;
      if (Date.now() - t0 > 3000) { render(); return; }
      setTimeout(chk, 300);
    })();
  }
  if (document.readyState === 'complete') watch(); else window.addEventListener('load', watch);
})();
