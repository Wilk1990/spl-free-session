from playwright.sync_api import sync_playwright
import sys
page=sys.argv[1]; mode=sys.argv[2]; sels=sys.argv[3:]
URL='http://127.0.0.1:8765/spl4/dist/local-%s.html'%page
with sync_playwright() as p:
    b=p.chromium.launch()
    if mode=='m':
        kw=dict(p.devices['iPhone 13']); kw['device_scale_factor']=1
    else: kw=dict(viewport={'width':1440,'height':900},device_scale_factor=1)
    ctx=b.new_context(**kw); pg=ctx.new_page(); errs=[]
    pg.on('console',lambda m: errs.append(m.text) if m.type=='error' else None)
    pg.on('pageerror',lambda e: errs.append('PAGEERROR '+str(e)))
    pg.on('requestfailed',lambda r: errs.append('FAILED '+r.url[-60:]) if '.mp4' not in r.url else None)
    pg.goto(URL); pg.wait_for_timeout(1200)
    h=pg.evaluate('document.documentElement.scrollHeight')
    for y in range(0,h,500):
        pg.evaluate('window.scrollTo(0,%d)'%y); pg.wait_for_timeout(70)
    pg.wait_for_timeout(700)
    ov=pg.evaluate('document.documentElement.scrollWidth-document.documentElement.clientWidth')
    print(page,mode,'height',h,'overflow',ov,'errors',errs[:6])
    for s in sels:
        name,sel=s.split('=',1)
        if sel=='FULL':
            pg.evaluate('window.scrollTo(0,0)'); pg.wait_for_timeout(300); pg.screenshot(path='shots/%s_%s_%s.png'%(page,mode,name),full_page=True)
        else:
            el=pg.locator(sel).first; el.scroll_into_view_if_needed(); pg.wait_for_timeout(500); el.screenshot(path='shots/%s_%s_%s.png'%(page,mode,name))
    b.close()
