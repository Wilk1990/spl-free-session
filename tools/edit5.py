"""Dec 9: booking walkthrough video (Loom, loads on click) in a new section below the FAQ. The daily schedule strip is added to the same section once its link is known."""
import io
def load(p): return io.open(p,encoding='utf-8').read()
def save(p,s): io.open(p,'w',encoding='utf-8').write(s)
def rep(s,a,b,n=1):
    c=s.count(a); assert c==n,'expected %d found %d: %r'%(n,c,a[:60]); return s.replace(a,b)
LOOM='741be368493c4c998be3d4404faef8ec'
POSTER='https://cdn.loom.com/sessions/thumbnails/741be368493c4c998be3d4404faef8ec-7cabc0c4c37b7f94.jpg'
m=load('c/main.html')
sec='''  <!-- ===== SCHEDULE + HOW TO BOOK ===== -->
  <section class="spl-sec spl-how" id="how-to-book">
    <div class="spl-wrap">
      <!-- SCHEDULE STRIP -->
      <div class="spl-how-grid">
        <div class="spl-reveal-l">
          <span class="spl-eyebrow">Booking Help</span>
          <h2 class="spl-display">Booking,<br> <span class="spl-o">Step By Step.</span></h2>
          <p>New to Bond Sports, our booking system? This short video shows you how to register for group training and how class passes work.</p>
          <div class="spl-facvid-chips"><span>90 second walkthrough</span><span>Group training registration</span><span>Class passes</span></div>
        </div>
        <div class="spl-reveal-r">
          <div class="spl-loom" data-loom="''' + LOOM + '''" role="button" tabindex="0" aria-label="Play the booking walkthrough video">
            <img src="''' + POSTER + '''" alt="" loading="lazy" decoding="async" width="1040" height="780" onerror="this.style.display='none'">
            <span class="spl-loom-play" aria-hidden="true"></span>
            <span class="spl-loom-chip"><i></i>Watch how to book · 1:31</span>
          </div>
        </div>
      </div>
    </div>
  </section>

'''
m=rep(m,'  <!-- ===== FINAL CTA ===== -->\n',sec+'  <!-- ===== FINAL CTA ===== -->\n')
save('c/main.html',m)

j=load('c/script.js')
a='  /* ---------- v9: inquiry forms hand the request to the hidden Onepage form on the same page.'
new='''  /* ---------- v10: booking walkthrough (Loom) only loads once the visitor presses play ---------- */
  (function () {
    var looms = root.querySelectorAll('.spl-loom[data-loom]');
    function play(el) {
      if (el.getAttribute('data-on')) return;
      el.setAttribute('data-on', '1');
      var f = document.createElement('iframe');
      f.src = 'https://www.loom.com/embed/' + el.getAttribute('data-loom') + '?autoplay=1&hide_owner=true&hide_share=true&hide_title=true&hideEmbedTopBar=true';
      f.title = 'How to book at Soccer Performance Lab';
      f.setAttribute('allow', 'autoplay; fullscreen');
      f.setAttribute('allowfullscreen', '');
      el.appendChild(f);
      el.classList.add('is-on');
      el.removeAttribute('role'); el.removeAttribute('tabindex');
      track('spl_booking_video', '');
    }
    for (var i = 0; i < looms.length; i++) {
      looms[i].addEventListener('click', function () { play(this); });
      looms[i].addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); play(this); } });
    }
  })();

'''
j=rep(j,a,new+a)
save('c/script.js',j)

c=load('c/styles.css')
c+='''
/* v10 (Dec 9): schedule + booking walkthrough section below the FAQ */
.spl .spl-how{background:var(--black-2);border-top:1px solid var(--line)}
.spl .spl-how-grid{display:grid;grid-template-columns:.8fr 1.2fr;gap:64px;align-items:center}
.spl .spl-how h2{font-size:clamp(38px,4.8vw,66px);color:#fff;margin-top:20px}
.spl .spl-how p{font-size:17px;color:var(--text-soft);margin-top:22px;line-height:1.65}
.spl .spl-loom{position:relative;display:block;width:100%;aspect-ratio:4/3;overflow:hidden;background:#111;border:1px solid var(--line-2);cursor:pointer;box-shadow:0 50px 100px -40px rgba(0,0,0,.9),0 0 80px -30px var(--orange-glow)}
.spl .spl-loom img{position:absolute;top:0;left:0;width:100%;height:100%;-o-object-fit:cover;object-fit:cover;opacity:.72;-webkit-transition:opacity .4s,-webkit-transform 1.1s var(--ease);transition:opacity .4s,transform 1.1s var(--ease)}
.spl .spl-loom:hover img{opacity:.9;-webkit-transform:scale(1.03);transform:scale(1.03)}
.spl .spl-loom iframe{position:absolute;top:0;left:0;width:100%;height:100%;border:0;z-index:3;background:#000}
.spl .spl-loom-play{position:absolute;top:50%;left:50%;z-index:2;width:86px;height:86px;margin:-43px 0 0 -43px;border-radius:50%;background:var(--orange);box-shadow:0 0 0 10px rgba(233,100,3,.25),0 18px 40px -10px rgba(0,0,0,.8);-webkit-transition:-webkit-transform .35s var(--ease);transition:transform .35s var(--ease)}
.spl .spl-loom-play::after{content:"";position:absolute;top:50%;left:50%;margin:-13px 0 0 -8px;border-style:solid;border-width:13px 0 13px 22px;border-color:transparent transparent transparent #fff}
.spl .spl-loom:hover .spl-loom-play,.spl .spl-loom:focus-visible .spl-loom-play{-webkit-transform:scale(1.08);transform:scale(1.08)}
.spl .spl-loom:focus-visible{outline:3px solid var(--mint);outline-offset:3px}
.spl .spl-loom-chip{position:absolute;left:14px;bottom:14px;z-index:2;display:flex;align-items:center;gap:9px;padding:10px 13px;background:rgba(10,10,10,.78);font-family:var(--font-head);font-weight:800;font-size:11.5px;letter-spacing:.1em;text-transform:uppercase;color:#fff}
.spl .spl-loom-chip i{width:7px;height:7px;border-radius:50%;background:var(--orange);flex-shrink:0}
.spl .spl-loom.is-on{cursor:default}
.spl .spl-loom.is-on img,.spl .spl-loom.is-on .spl-loom-play,.spl .spl-loom.is-on .spl-loom-chip{display:none}
@media(max-width:980px){
  .spl .spl-how-grid{grid-template-columns:1fr;gap:34px}
  .spl .spl-loom-play{width:72px;height:72px;margin:-36px 0 0 -36px}
}
'''
save('c/styles.css',c)
