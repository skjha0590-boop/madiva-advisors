#!/usr/bin/env python3
"""Browser tests (needs playwright): navigation clicks, form validation, form submit (mocked), WhatsApp fallback, QR decode."""
import asyncio,os,json,glob
from playwright.async_api import async_playwright
D=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','dist'))
U='file://'+D+'/'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); res=[]
        def ok(n,c): res.append((n,c)); print('PASS' if c else 'FAIL',n)
        # navigation: from home click every header/footer/service link on desktop and mobile
        for label,vp in [('desktop',(1366,900)),('mobile',(390,844))]:
            pg=await b.new_page(viewport={'width':vp[0],'height':vp[1]})
            await pg.goto(U+'index.html')
            hrefs=await pg.eval_on_selector_all('a[href]','els=>[...new Set(els.map(e=>e.getAttribute("href")))]')
            internal=[h for h in hrefs if not h.startswith(('http','tel:','mailto:','#'))]
            bad=[]
            for h in internal:
                r=await pg.goto(U+h.split('#')[0]); 
                if not await pg.title() or '404' in (await pg.title()): bad.append(h)
            ok('%s: %d internal links open real pages'%(label,len(internal)),not bad)
            errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
            for f in sorted(glob.glob(D+'/*.html')):
                await pg.goto('file://'+f)
            ok('%s: no JS errors on any page'%label,not errs)
        # menu toggle works on mobile
        pg=await b.new_page(viewport={'width':390,'height':844}); await pg.goto(U+'index.html')
        await pg.click('.burger'); ok('mobile menu opens',await pg.is_visible('#nav a[href="contact.html"]'))
        await pg.click('#nav a[href="contact.html"]'); ok('menu link navigates to Contact',pg.url.endswith('contact.html'))
        # form validation
        async def tryform(**kw):
            await pg.goto(U+'contact.html')
            for k,v in kw.items(): await pg.fill('[name=%s]'%k,v)
            await pg.click('#enq button'); return await pg.inner_text('#fmsg')
        ok('empty name rejected','name' in (await tryform(name='A')).lower())
        ok('bad mobile rejected','10-digit' in await tryform(name='Test User',phone='12345',message='Need GST help'))
        ok('bad email rejected','valid email' in await tryform(name='Test User',phone='8961381535',email='x@y',message='Need GST help'))
        ok('PAN in message blocked','PAN' in await tryform(name='Test User',phone='8961381535',message='PAN ABCDE1234F here'))
        # WhatsApp fallback (no key): capture window.open
        await pg.goto(U+'contact.html')
        await pg.evaluate('window.__o=null;window.open=(u)=>{window.__o=u;return null}')
        for k,v in dict(name='Test User',phone='98300 12345',message='Need GST registration help').items(): await pg.fill('[name=%s]'%k,v)
        await pg.click('#enq button'); u=await pg.evaluate('window.__o')
        ok('WhatsApp fallback opens wa.me/918961381535 with prefilled text',bool(u) and u.startswith('https://wa.me/918961381535?text=') and 'Need%20GST' in u)
        ok('honeypot present',await pg.locator('input.hp').count()==1)
        # Web3Forms path with mocked API
        ctx=await b.new_context(); 
        await ctx.add_init_script('window.__KEY=1')
        pg2=await ctx.new_page(); payload={}
        async def handler(route):
            payload.update(json.loads(route.request.post_data)); await route.fulfill(status=200,content_type='application/json',body='{"success":true}')
        await pg2.route('https://api.web3forms.com/submit',handler)
        await pg2.route('**/assets/config.js',lambda r:r.fulfill(status=200,content_type='application/javascript',body='window.SITE_CONFIG={WEB3FORMS_KEY:"TEST-KEY",WHATSAPP:"918961381535"}'))
        await pg2.goto(U+'contact.html')
        for k,v in dict(name='Test User',phone='9830012345',email='a@b.com',message='Need GST registration help').items(): await pg2.fill('[name=%s]'%k,v)
        await pg2.click('#enq button'); await pg2.wait_for_timeout(500)
        ok('Web3Forms submit sends key+fields and shows success','Thank you' in await pg2.inner_text('#fmsg') and payload.get('access_key')=='TEST-KEY' and payload.get('phone')=='9830012345')
        # QR page
        pg=await b.new_page(); await pg.goto(U+'qr.html'); await pg.locator('#qrc').screenshot(path='/tmp/qrchk.png')
        try:
            import zxingcpp; from PIL import Image
            t=[r.text for r in zxingcpp.read_barcodes(Image.open('/tmp/qrchk.png'))]
            ok('qr.html QR decodes to profile.html of the page address',t==[U+'profile.html'])
        except ImportError: print('skip qr decode')
        await b.close()
        print('\n%d/%d passed'%(sum(c for _,c in res),len(res)))
asyncio.run(main())
