(function (w, d) {
  'use strict';

  var BASE_URL = 'https://skylineip.s3.sa-east-1.amazonaws.com/Tour+Virtual/unio88/galeria-vistas/';
  var GALLERY_URL = BASE_URL + 'index.html';
  var LOCATION_URL = BASE_URL + 'localizacao.html';
  var overlay = null;
  var msgHandler = null;

  function _injectStyles() {
    if (d.getElementById('_gc_styles')) return;
    var s = d.createElement('style');
    s.id = '_gc_styles';
    s.textContent = '@keyframes _gcIn{from{opacity:0}to{opacity:1}}@keyframes _gcOut{to{opacity:0}}';
    d.head.appendChild(s);
  }

  function _open(url) {
    if (overlay) _close();
    _injectStyles();

    overlay = d.createElement('div');
    overlay.id = '_gc_overlay';
    overlay.style.cssText = 'position:fixed;inset:0;z-index:2147483646;animation:_gcIn 0.3s ease both;';

    var iframe = d.createElement('iframe');
    iframe.src = url;
    iframe.style.cssText = 'width:100%;height:100%;border:none;display:block;background:#FFFFFF;';
    iframe.setAttribute('allow', 'fullscreen');

    overlay.appendChild(iframe);
    d.body.appendChild(overlay);

    msgHandler = function (e) {
      if (e.data && e.data.action === 'closeGallery') _close();
    };
    w.addEventListener('message', msgHandler);
  }

  function _close() {
    if (!overlay) return;
    overlay.style.animation = '_gcOut 0.25s ease forwards';
    var ref = overlay;
    setTimeout(function () { if (ref.parentNode) ref.parentNode.removeChild(ref); }, 260);
    overlay = null;
    if (msgHandler) { w.removeEventListener('message', msgHandler); msgHandler = null; }
  }

  // GaleriaImagens(1) abre · GaleriaImagens(0) fecha
  w.GaleriaImagens = function (show) { if (show === 1) _open(GALLERY_URL); else _close(); };

  // GaleriaLocalizacao(1) abre a página de localização (mapa), separada da galeria · GaleriaLocalizacao(0) fecha
  w.GaleriaLocalizacao = function (show) { if (show === 1) _open(LOCATION_URL); else _close(); };

}(window, document));
