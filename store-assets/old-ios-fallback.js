/* Zahraafit: show HTML sections on older iPhones (iOS before 16.4) */
(function(){
  if (window.HTMLScriptElement && HTMLScriptElement.supports && HTMLScriptElement.supports('importmap')) return;
  function run(){
    var els = document.querySelectorAll('salla-custom-component[component-name="html-content"]');
    for (var i = 0; i < els.length; i++) {
      var el = els[i]; if (el.__zfFb) continue; el.__zfFb = 1;
      var cfg; try { cfg = JSON.parse(el.getAttribute('config')); } catch (e) { continue; }
      if (!cfg || !cfg.code) continue;
      var box = document.createElement('div'); box.className = 's-block s-block-html-content';
      box.innerHTML = cfg.code;
      el.parentNode.replaceChild(box, el);
    }
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', run); else run();
})();
