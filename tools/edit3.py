"""Dec 7: Athletic Performance price block made clear (5 sessions next to $300, other packs as rows), rental page section 03 links to /clubrental."""
import io
def load(p): return io.open(p,encoding='utf-8').read()
def save(p,s): io.open(p,'w',encoding='utf-8').write(s)
def rep(s,a,b,n=1):
    c=s.count(a); assert c==n,'expected %d found %d: %r'%(n,c,a[:60]); return s.replace(a,b)

m=load('c/main.html')
m=rep(m,'<div class="spl-prog-price"><span class="pp-pre">Starting at</span><span class="pp-big">$300</span><span class="pp-small">5 sessions · 10 sessions $550 · 20 sessions $1,000</span></div>',
 '<div class="spl-prog-price"><span class="pp-big">$300</span><span class="pp-unit">5 Sessions</span></div>\n'
 '            <div class="spl-packs"><div><b>$550</b><span>10 Sessions</span></div><div><b>$1,000</b><span>20 Sessions</span></div></div>')
save('c/main.html',m)

r=load('c/rental.html')
old='<a href="https://bondsports.co/online-rentals/organization/659/portal/804?duration=60&amp;view=list&amp;productId=191369" class="spl-btn spl-btn-dark" style="margin-top:26px" data-cta="rental_form_book"><span class="spl-btn-in">Book Field Rental Online <span class="spl-arr">→</span></span></a>'
new=('<div class="spl-rbtns">\n'
 '            <a href="/clubrental" class="spl-btn spl-btn-primary" data-cta="rental_to_club"><span class="spl-btn-in">Club Rental Options <span class="spl-arr">→</span></span></a>\n'
 '            <a href="https://bondsports.co/online-rentals/organization/659/portal/804?duration=60&amp;view=list&amp;productId=191369" class="spl-btn spl-btn-dark" data-cta="rental_form_book"><span class="spl-btn-in">Book Field Rental Online <span class="spl-arr">→</span></span></a>\n'
 '          </div>')
r=rep(r,old,new)
save('c/rental.html',r)

c=load('c/styles.css')
c+='''
/* v8 (Dec 7): Athletic Performance packs as clear rows, two buttons in rental section 03 */
.spl .spl-prog-price .pp-unit{font-family:var(--font-head);font-weight:900;font-size:17px;letter-spacing:.06em;text-transform:uppercase;color:#fff}
.spl .spl-packs{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:14px}
.spl .spl-packs div{display:flex;align-items:baseline;gap:10px;padding:12px 14px;background:var(--black);border:1px solid var(--line-2)}
.spl .spl-packs b{font-family:var(--font-display);font-weight:400;font-size:26px;line-height:1;color:#fff}
.spl .spl-packs span{font-family:var(--font-head);font-weight:800;font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:var(--text-soft);white-space:nowrap}
.spl .spl-rbtns{display:flex;flex-wrap:wrap;gap:12px;margin-top:26px}
@media(max-width:600px){
  .spl .spl-rbtns{flex-direction:column}
  .spl .spl-rbtns .spl-btn{width:100%}
}
'''
save('c/styles.css',c)
