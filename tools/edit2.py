"""Dec 6, second round: Mini Ballers naming, new private training link, Athletic Performance packs, facility video on the club page."""
import io
OLD='https://bondsports.co/online-rentals/organization/659/portal/678?duration=60&amp;productId=181468&amp;view=list'
NEW='https://bondsports.co/activity/programs/CO_ED-adult-SOCCER/18434'
def load(p): return io.open(p,encoding='utf-8').read()
def save(p,s): io.open(p,'w',encoding='utf-8').write(s)
def rep(s,a,b,n):
    c=s.count(a); assert c==n,'expected %d found %d: %r'%(n,c,a[:60]); return s.replace(a,b)

m=load('c/main.html')
m=rep(m,OLD+' (replace once)',NEW,1); m=rep(m,OLD,NEW,2)
m=rep(m,'Little Ballers','Mini Ballers',6)
m=rep(m,'<div class="spl-prog-price"><span class="pp-big">$300</span><span class="pp-small">full 10 week program</span></div>',
        '<div class="spl-prog-price"><span class="pp-pre">Starting at</span><span class="pp-big">$300</span><span class="pp-small">5 sessions · 10 sessions $550 · 20 sessions $1,000</span></div>',1)
save('c/main.html',m)

r=load('c/rental.html')
r=rep(r,OLD+' (replace once)',NEW,1); r=rep(r,OLD,NEW,1)
r=rep(r,'Little Ballers','Mini Ballers',2)
save('c/rental.html',r)

k=load('mk_club.py')
a='''      <div class="spl-cgal spl-reveal">'''
b='''      <div class="spl-facvid-frame spl-rvid spl-reveal">
        <video class="spl-autovid" muted playsinline loop preload="none" poster="\'\'\' + BASE + \'\'\'site/video/facility2-poster.jpg" data-src="\'\'\' + BASE + \'\'\'site/video/facility2.mp4" aria-label="Video tour of the empty Soccer Performance Lab facility"></video>
        <span class="spl-reel-chip"><i></i>Facility tour · 1 Shore Rd, Glenwood Landing</span>
      </div>
      <div class="spl-cgal spl-reveal">'''
k=rep(k,a,b,1)
save('mk_club.py',k)
