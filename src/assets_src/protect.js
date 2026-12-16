/* MADIVA - light-touch content protection. Deters casual copying only; it is not a security control and does not
   stop screenshots, developer tools, OCR or viewing page source. Forms, links, buttons, inputs, login/portal pages,
   accessibility tools and downloads are never blocked. Real protection is server-side (login, RLS) and repository access control.
   ONE central switch: assets/config.js -> SITE_CONFIG.PROTECT.enabled (true/false). Other options there are listed in docs/SECURITY.md. */
(function(){
  'use strict';
  var C=(window.SITE_CONFIG&&window.SITE_CONFIG.PROTECT)||{};
  function opt(k,d){return typeof C[k]==='undefined'?d:C[k];}
  if(!opt('enabled',true))return;
  if(/(client-(login|signup|dashboard|portal)|admin\/|login|register|signup|dashboard)/i.test(location.pathname))return;
  var PROT='img,[data-protect],article.prose,.insight-body,main#main,header,footer.ft2';
  var ALLOW='input,textarea,select,button,a,label,form,address,[contenteditable],[data-allow],[role="button"],.qa-contact';
  function inProt(t){return t&&t.closest&&t.closest(PROT)&&!t.closest(ALLOW);}
  function inField(t){return t&&t.closest&&t.closest('input,textarea,select,[contenteditable]');}
  if(opt('contextMenu',true))document.addEventListener('contextmenu',function(e){if(inProt(e.target))e.preventDefault();});
  if(opt('copy',true)){
    var sel=function(e){var s=window.getSelection&&window.getSelection();if(s&&s.anchorNode){var n=s.anchorNode.nodeType===1?s.anchorNode:s.anchorNode.parentElement;if(inProt(n)){e.preventDefault();}}};
    document.addEventListener('copy',sel);document.addEventListener('cut',sel);
    var st=document.createElement('style');
    st.textContent='[data-protect],article.prose,.insight-body,main#main,header,footer.ft2{-webkit-user-select:none;user-select:none}main#main a,header a,footer.ft2 a,[data-protect] a,article.prose a,.insight-body a,main#main input,main#main textarea,main#main select,main#main address,.qa-contact{-webkit-user-select:text;user-select:text}';
    document.head.appendChild(st);
  }
  if(opt('imageDrag',true)){
    document.addEventListener('dragstart',function(e){if(e.target&&e.target.tagName==='IMG')e.preventDefault();});
    var s2=document.createElement('style');s2.textContent='img{-webkit-user-drag:none}';document.head.appendChild(s2);
  }
  /* View-source and developer-tools shortcuts: Ctrl/Cmd+U, Ctrl/Cmd+Shift+I/J/C, F12. A single press is discouraged, once.
     Never applied inside form fields, never combined with Tab/arrow/Enter/Space keys, so keyboard navigation and assistive tech are unaffected.
     Browsers may ignore the request, and the menu route always remains. */
  if(opt('shortcuts',true)){
    document.addEventListener('keydown',function(e){
      if(inField(e.target))return;
      var k=(e.key||'').toLowerCase(),m=e.ctrlKey||e.metaKey;
      var hit=(k==='f12')||(m&&!e.altKey&&k==='u')||(m&&e.shiftKey&&(k==='i'||k==='j'||k==='c'));
      if(hit){e.preventDefault();}
    });
  }
})();
