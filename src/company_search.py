# Company search page (open-data MCA company master, served by our own backend function). No external links, no MCA redirect.
API='https://mysdjdkgpwudrrrwdgag.supabase.co/functions/v1/company-search'
CSS='''<style>
.cs{background:#FFFDF8;padding:40px 0 56px}.cs-w{max-width:980px;margin:0 auto;padding:0 16px}
.cs-box{background:#fff;border:1px solid #e3d9c2;border-top:3px solid #B8892B;border-radius:6px;padding:20px;box-shadow:0 6px 24px rgba(10,24,48,.07)}
.cs-row{display:flex;gap:10px;flex-wrap:wrap}.cs-in{position:relative;flex:1 1 320px}
.cs-in input,.cs-row select{width:100%;box-sizing:border-box;padding:14px 14px;border:1px solid #c9bd9f;border-radius:4px;font-size:16px;color:#0A1830;background:#fff}
.cs-row select{width:auto;flex:0 0 auto}
.cs-btn{padding:14px 24px;border:0;border-radius:4px;background:#0A1830;color:#fff;font-weight:700;font-size:15px;cursor:pointer;box-shadow:inset 0 -3px 0 #B8892B}
.cs-btn:disabled{opacity:.6;cursor:wait}
.cs-sug{position:absolute;left:0;right:0;top:100%;z-index:20;background:#fff;border:1px solid #c9bd9f;border-top:0;border-radius:0 0 4px 4px;max-height:320px;overflow:auto;display:none;box-shadow:0 10px 24px rgba(10,24,48,.15)}
.cs-sug.on{display:block}.cs-sug div{padding:10px 14px;cursor:pointer;border-bottom:1px solid #f0e9d6;font-size:14px;color:#0A1830}
.cs-sug div small{display:block;color:#6b7280;font-size:12px}.cs-sug div[aria-selected=true],.cs-sug div:hover{background:#FFF6DC}
.cs-hint{margin:10px 0 0;color:#4a5568;font-size:13px}
.cs-st{margin:18px 0 8px;color:#0A1830;font-size:14px;min-height:20px}
.cs-spin{display:inline-block;width:14px;height:14px;border:2px solid #C6A15B;border-top-color:#0A1830;border-radius:50%;animation:cs .8s linear infinite;vertical-align:-2px;margin-right:6px}
@keyframes cs{to{transform:rotate(360deg)}}
.cs-err{color:#9b1c1c;background:#fdecec;border-left:3px solid #9b1c1c;padding:10px 14px;border-radius:3px}
.cs-card{background:#fff;border:1px solid #e3d9c2;border-left:4px solid #B8892B;border-radius:4px;padding:16px 18px;margin:0 0 12px}
.cs-card h3{margin:0 0 6px;font-family:Georgia,serif;color:#0A1830;font-size:19px;line-height:1.3}
.cs-card dl{display:grid;grid-template-columns:170px 1fr;gap:4px 14px;margin:8px 0 0;font-size:14px}
.cs-card dt{color:#6b7280}.cs-card dd{margin:0;color:#1a202c;word-break:break-word}
.cs-card .na{color:#8a8f98;font-style:italic}
.cs-note{margin-top:20px;padding:14px 16px;background:#fff;border-left:3px solid #B8892B;color:#4a5568;font-size:13px;line-height:1.6}
.cs-lim{margin-top:16px;display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:10px}
.cs-lim div{background:#fff;border:1px solid #e3d9c2;border-radius:4px;padding:12px 14px;font-size:13px;color:#4a5568}.cs-lim b{display:block;color:#0A1830;margin-bottom:2px}
@media(max-width:620px){.cs-card dl{grid-template-columns:1fr;gap:0}.cs-card dt{margin-top:8px}.cs-btn{width:100%}.cs-row select{width:100%}}
</style>'''
JS='''<script>
(function(){var API="%s",q=document.getElementById("cs-q"),sug=document.getElementById("cs-sug"),btn=document.getElementById("cs-go"),st=document.getElementById("cs-state"),cat=document.getElementById("cs-cat"),out=document.getElementById("cs-out"),stat=document.getElementById("cs-stat"),timer,last="",data=[],sel=-1,seq=0;
function el(t,c,x){var n=document.createElement(t);if(c)n.className=c;if(x!=null)n.textContent=x;return n}
function norm(v){return v.replace(/\\s+/g," ").trim()}
function call(v,mode){var u=API+"?q="+encodeURIComponent(v)+"&mode="+mode+(st.value?"&state="+encodeURIComponent(st.value):"");return fetch(u,{headers:{Accept:"application/json"}}).then(function(r){return r.json().then(function(j){if(!r.ok)throw new Error(j.error||"Search failed.");return j})})}
function dec(cin){var m=/^([LU])(\\d{5})([A-Z]{2})(\\d{4})([A-Z]{3})(\\d{6})$/.exec(cin);return m?{listed:m[1]==="L"?"Listed":"Unlisted",nic:m[2],state:m[3],year:m[4],type:m[5]}:null}
var TYPES={PTC:"Private company",PLC:"Public company",OPC:"One Person Company",NPL:"Not-for-profit (Section 8)",GOI:"Government company",FTC:"Subsidiary of foreign company",SGC:"State government company",ULL:"Unlimited company with liability",ULT:"Unlimited company",GAP:"Guarantee and association (public)",GAT:"Guarantee and association (private)",PLC:"Public company"};
function row(dl,k,v){var d1=el("dt",null,k),d2=el("dd",v?null:"na",v||"Not available in open data");dl.appendChild(d1);dl.appendChild(d2)}
function card(r){var c=el("div","cs-card");c.appendChild(el("h3",null,r.name));var dl=el("dl");row(dl,"CIN",r.cin);var d=dec(r.cin);row(dl,"Year of incorporation (from CIN)",d?d.year:null);row(dl,"Listing (from CIN)",d?d.listed:null);row(dl,"Type (from CIN)",d?(TYPES[d.type]||d.type):null);row(dl,"Category",r.category);row(dl,"Sub-category",r.sub_category);row(dl,"ROC",r.roc_code);row(dl,"State (data set)",r.state?r.state.replace(/\\b\\w/g,function(x){return x.toUpperCase()}):null);row(dl,"Registered office address",null);row(dl,"Status",null);row(dl,"Authorised / paid-up capital",null);row(dl,"Directors and DIN",null);row(dl,"Data source",r.source+(r.source_updated?" (updated "+r.source_updated+")":""));c.appendChild(dl);return c}
function render(j){out.textContent="";var rs=j.results||[];if(cat.value)rs=rs.filter(function(r){return (r.category||"")===cat.value});
if(j.unavailable){stat.textContent="";var e=el("div","cs-err",j.unavailable);out.appendChild(e);return}
stat.textContent=rs.length?rs.length+" matching record"+(rs.length>1?"s":"")+" found":"No matching record found in the open-data set.";
rs.forEach(function(r){out.appendChild(card(r))});
var cats={};(j.results||[]).forEach(function(r){if(r.category)cats[r.category]=1});var cur=cat.value;cat.textContent="";var o=el("option",null,"All categories");o.value="";cat.appendChild(o);Object.keys(cats).forEach(function(k){var x=el("option",null,k);x.value=k;cat.appendChild(x)});cat.value=cur}
function go(){var v=norm(q.value);hide();if(v.length<2){stat.textContent="Enter at least 2 characters.";return}
var my=++seq;btn.disabled=true;stat.textContent="";var s=el("span","cs-spin");stat.appendChild(s);stat.appendChild(document.createTextNode("Searching..."));out.textContent="";
call(v,"search").then(function(j){if(my!==seq)return;render(j)}).catch(function(e){if(my!==seq)return;stat.textContent="";out.textContent="";out.appendChild(el("div","cs-err",e.message||"Search is temporarily unavailable. Please try again."))}).then(function(){btn.disabled=false})}
function hide(){sug.className="cs-sug";sug.textContent="";sel=-1}
function suggest(){var v=norm(q.value);if(v.length<3||v===last){if(v.length<3)hide();return}last=v;
call(v,"suggest").then(function(j){if(norm(q.value)!==v)return;data=j.results||[];sug.textContent="";if(!data.length||j.type!=="name"){hide();return}
data.forEach(function(r,i){var d=el("div",null,r.name);d.setAttribute("role","option");var s=el("small",null,r.cin);d.appendChild(s);d.onmousedown=function(e){e.preventDefault();q.value=r.name;hide();go()};sug.appendChild(d)});sug.className="cs-sug on"}).catch(function(){hide()})}
q.addEventListener("input",function(){clearTimeout(timer);timer=setTimeout(suggest,250)});
q.addEventListener("keydown",function(e){var items=sug.children;if(e.key==="ArrowDown"&&items.length){e.preventDefault();sel=(sel+1)%%items.length}else if(e.key==="ArrowUp"&&items.length){e.preventDefault();sel=(sel-1+items.length)%%items.length}else if(e.key==="Enter"){if(sel>=0&&data[sel]){e.preventDefault();q.value=data[sel].name}e.preventDefault();go();return}else if(e.key==="Escape"){hide();return}else return;
for(var i=0;i<items.length;i++)items[i].setAttribute("aria-selected",i===sel?"true":"false")});
q.addEventListener("blur",function(){setTimeout(hide,150)});btn.addEventListener("click",go);cat.addEventListener("change",function(){if(norm(q.value).length>=2)go()});st.addEventListener("change",function(){if(norm(q.value).length>=2)go()});
})();</script>'''%API
def build():
    return (CSS+'<main id="main"><section class="cs"><div class="cs-w"><div class="cs-box" role="search">'
     '<div class="cs-row"><div class="cs-in"><input id="cs-q" type="search" maxlength="80" autocomplete="off" placeholder="Company name or CIN" aria-label="Company name or CIN" aria-autocomplete="list" aria-controls="cs-sug"><div id="cs-sug" class="cs-sug" role="listbox"></div></div>'
     '<select id="cs-state" aria-label="State"><option value="">All loaded states</option><option value="west bengal">West Bengal</option></select>'
     '<select id="cs-cat" aria-label="Category"><option value="">All categories</option></select>'
     '<button id="cs-go" class="cs-btn" type="button">Search</button></div>'
     '<p class="cs-hint">Search by company name (suggestions appear as you type) or by the 21-character CIN. No login is needed.</p></div>'
     '<p id="cs-stat" class="cs-st" role="status" aria-live="polite"></p><div id="cs-out" aria-live="polite"></div>'
     '<div class="cs-lim"><div><b>Companies and CIN</b>Available from the Government open-data company master (West Bengal loaded first; other states are added in stages).</div>'
     '<div><b>LLP name and LLPIN</b>Not available. The Government does not publish an open LLP master dataset.</div>'
     '<div><b>Director name and DIN</b>Not available. Director data is not published as open data.</div></div>'
     '<p class="cs-note">Source: Ministry of Corporate Affairs company master data, published on data.gov.in under the Government Open Data License - India. The open dataset holds CIN, company name, ROC, category and sub-category only. Year of incorporation, listing and type are read from the CIN itself. Address, status, capital and directors are not in this dataset and are shown as not available. Results are an informational extract and may not reflect the latest MCA records; for official records and legal use, refer to the MCA portal. MADIVA ARTHNITI ADVISORS LLP is not connected with the Ministry of Corporate Affairs.</p>'
     '</div></section>')+JS+'</main>'
