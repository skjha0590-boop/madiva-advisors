(function(){
var S='http://127.0.0.1:47831/status',$=function(i){return document.getElementById(i)};
function set(id,t,ok){var e=$(id);e.textContent=t;e.className=ok===true?'ok':ok===false?'bad':'na'}
function show(s){
 if(!s){set('st-c','Connector not detected on this computer',false);set('st-i','Unknown',null);set('st-r','Unknown',null);set('st-l','Not verifiable by website',null);set('st-d','Unknown',null);return}
 set('st-c','Connector active',true);
 set('st-i',s.installed?'TallyPrime installed':'TallyPrime not found',s.installed);
 set('st-r',s.running?'Application running':'Not running',s.running);
 set('st-l','Not verifiable by website (your existing TallyPrime licence is used as it is)',null);
 set('st-d',s.defaultCompany==='configured'?'Default company configured; TallyPrime opens it on start':s.defaultCompany==='not configured'?'No default company configured in TallyPrime':'Decided by TallyPrime on start',null)}
function get(){return fetch(S,{mode:'cors',cache:'no-store'}).then(function(r){return r.ok?r.json():null}).catch(function(){return null})}
function poll(n,cb){get().then(function(s){if(s&&(s.running||!s.installed)||n<=0){cb(s)}else setTimeout(function(){poll(n-1,cb)},1000)})}
$('open').addEventListener('click',function(){
 if(!confirm('Allow madiva.in to start TallyPrime on THIS computer?\n\nOnly the application is started. No accounting data or licence details are read or sent.'))return;
 var m=$('msg');m.textContent='Starting TallyPrime...';
 location.href='madiva-tally://open';
 setTimeout(function(){poll(20,function(s){show(s);m.textContent=!s?'The MADIVA TallyPrime Launcher is not installed or was blocked. Install it from the box below, then try again.':!s.installed?'TallyPrime was not found on this computer. Install your licensed TallyPrime first.':s.running?'TallyPrime is running.':'TallyPrime did not start. Please open it from the Start menu.'})},1500)});
$('check').addEventListener('click',function(){location.href='madiva-tally://status';setTimeout(function(){get().then(show)},1500)});
get().then(show)
})();
