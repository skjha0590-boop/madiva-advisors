(function(){
var u=new URL('profile.html',location.href).href;
document.getElementById('qrurl').textContent=u;
var q=qrcode(0,'M');q.addData(u);q.make();
var c=document.getElementById('qrc'),x=c.getContext('2d'),n=q.getModuleCount(),pad=4,s=Math.floor(480/(n+2*pad)),w=s*(n+2*pad);
c.width=c.height=w;x.fillStyle='#fff';x.fillRect(0,0,w,w);x.fillStyle='#14284B';
for(var r=0;r<n;r++)for(var k=0;k<n;k++)if(q.isDark(r,k))x.fillRect((k+pad)*s,(r+pad)*s,s,s);
document.getElementById('dl').href=c.toDataURL('image/png');
})();
