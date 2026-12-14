/* MADIVA login captcha: 6 characters, capital letters mixed with digits, drawn on a canvas (no external service).
   This is a front-end deterrent only. Server-side protection (rate limits, lockout) is separate. */
(function(){
var L='ABCDEFGHJKLMNPQRSTUVWXYZ',D='23456789';
function rnd(n){var a=new Uint32Array(1);crypto.getRandomValues(a);return a[0]%n;}
function gen(){var c=[],i;for(i=0;i<3;i++)c.push(L.charAt(rnd(L.length)));for(i=0;i<3;i++)c.push(D.charAt(rnd(D.length)));
 for(i=c.length-1;i>0;i--){var j=rnd(i+1),t=c[i];c[i]=c[j];c[j]=t;}return c.join('');}
function draw(cv,code){var x=cv.getContext('2d'),w=cv.width,h=cv.height,i;x.fillStyle='#f4efe0';x.fillRect(0,0,w,h);
 for(i=0;i<7;i++){x.strokeStyle='rgba(14,31,61,'+(0.25+rnd(30)/100)+')';x.lineWidth=1+rnd(2);x.beginPath();x.moveTo(rnd(w),rnd(h));x.bezierCurveTo(rnd(w),rnd(h),rnd(w),rnd(h),rnd(w),rnd(h));x.stroke();}
 for(i=0;i<40;i++){x.fillStyle='rgba(184,137,43,.5)';x.fillRect(rnd(w),rnd(h),2,2);}
 for(i=0;i<code.length;i++){x.save();x.translate(14+i*(w-24)/code.length,h/2+(rnd(10)-5));x.rotate((rnd(40)-20)*Math.PI/180);x.font='bold '+(24+rnd(6))+'px Georgia,serif';x.fillStyle='#0E1F3D';x.textBaseline='middle';x.fillText(code.charAt(i),0,0);x.restore();}}
window.MADIVA_CAPTCHA={mount:function(el){var code=gen(),self={};
 el.innerHTML='<label for="cap_in" style="display:block;font-size:13px;font-weight:600;margin:14px 0 4px">Security code</label><div style="display:flex;align-items:center;gap:10px;flex-wrap:wrap"><canvas width="190" height="52" aria-label="Captcha image with 6 characters" style="border:1px solid #b9b2a0;border-radius:6px;max-width:100%"></canvas><button type="button" aria-label="Get a new code" style="margin:0;padding:8px 12px;background:#fff;color:#0E1F3D;border:1px solid #b9b2a0;border-radius:6px;cursor:pointer">&#8635; New code</button></div><input id="cap_in" type="text" inputmode="text" maxlength="6" autocomplete="off" autocapitalize="characters" spellcheck="false" placeholder="Type the 6 characters shown" style="margin-top:8px;text-transform:uppercase" required>';
 var cv=el.querySelector('canvas'),inp=el.querySelector('input'),bt=el.querySelector('button');
 function r(){code=gen();draw(cv,code);inp.value='';}
 bt.addEventListener('click',r);r();
 self.check=function(){var ok=inp.value.trim().toUpperCase()===code;if(!ok)r();return ok;};
 self.refresh=r;return self;}};
})();
