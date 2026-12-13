/* MADIVA - light-touch content protection. Deters casual copying only; it is not a security control and does not
   stop screenshots, developer tools, OCR or viewing page source. Forms, links, buttons, inputs, login/portal pages,
   accessibility tools and downloads are never blocked. Real protection is server-side (login, RLS) and repository access control. */
(function(){
  'use strict';
  if(/(client-(login|signup|dashboard|portal)|admin\/|login|register|signup|dashboard)/i.test(location.pathname))return;
  var PROT='img,[data-protect],article.prose,.insight-body,main#main,header,footer.ft2';
  var ALLOW='input,textarea,select,button,a,label,form,address,[contenteditable],[data-allow],[role="button"],.qa-contact';
  function inProt(t){return t&&t.closest&&t.closest(PROT)&&!t.closest(ALLOW);}
  document.addEventListener('contextmenu',function(e){if(inProt(e.target))e.preventDefault();});
  function sel(e){var s=window.getSelection&&window.getSelection();if(s&&s.anchorNode){var n=s.anchorNode.nodeType===1?s.anchorNode:s.anchorNode.parentElement;if(inProt(n)){e.preventDefault();}}}
  document.addEventListener('copy',sel);
  document.addEventListener('cut',sel);
  document.addEventListener('dragstart',function(e){if(e.target&&e.target.tagName==='IMG')e.preventDefault();});
  var st=document.createElement('style');
  st.textContent='[data-protect],article.prose,.insight-body,main#main,header,footer.ft2{-webkit-user-select:none;user-select:none}main#main a,header a,footer.ft2 a,[data-protect] a,article.prose a,.insight-body a,main#main input,main#main textarea,main#main select,main#main address,.qa-contact{-webkit-user-select:text;user-select:text}img{-webkit-user-drag:none}';
  document.head.appendChild(st);
})();
