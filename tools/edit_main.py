"""Dec 6 changes to the main page (c/main.html) and the shared footer text on the rental page."""
import re, io

class Doc:
    def __init__(self, p): self.p = p; self.s = io.open(p, encoding='utf-8').read()
    def rep(self, a, b, n=1):
        c = self.s.count(a)
        assert c == n, '%s: expected %d, found %d: %r' % (self.p, n, c, a[:70])
        self.s = self.s.replace(a, b)
    def cut(self, start, end, new):
        i = self.s.index(start); j = self.s.index(end, i)
        self.s = self.s[:i] + new + self.s[j:]
    def save(self): io.open(self.p, 'w', encoding='utf-8').write(self.s)

ICO_T = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>'
ICO_P = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><circle cx="12" cy="8" r="4"/><path d="M4 21c0-4 4-6 8-6s8 2 8 6"/></svg>'
ICO_C = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/></svg>'
BASE = 'https://wilk1990.github.io/spl-free-session/'
# "/./" keeps the site wide Bond link script from sending this link to the general IQ Lab page (it matches on program id 17135)
ATH = 'https://bondsports.co/./activity/programs/CO_ED-youth-SOCCER/17135/season/Athletic%20Performance%202012-2015/152190'

m = Doc('c/main.html')

# ---- ages: Little Ballers now 6 to 8, so the youngest age on the page is 6 ----
m.rep('for ages 5 to 18 on Long Island', 'for ages 6 to 18 on Long Island')
m.rep('Ages <span class="spl-o">5 To 18.</span>', 'Ages <span class="spl-o">6 To 18.</span>')
m.rep('Building complete players ages 5 to 18', 'Building complete players ages 6 to 18')
m.rep(ICO_P + 'Ages 5 to 8</span>', ICO_P + 'Ages 6 to 8</span>')
m.rep('Little Ballers is built for ages 5 to 8.', 'Little Ballers is built for ages 6 to 8.')
m.rep('<p>Four ways to train at SPL.', '<p>Five ways to train at SPL.')

# ---- free trial: two Saturday slots by birth year ----
m.rep('<li>Free for new players, ages 8 to 18</li>\n            <li>Saturdays at 10 AM and 11 AM</li>',
      '<li>Free for new players</li>\n            <li>Every Saturday, 2 slots: 10 AM and 11 AM</li>')
m.rep('<article class="spl-prog is-free">', '<article class="spl-prog is-free is-wide">')
m.rep(ICO_P + 'Ages 8 to 18</span>\n              <span>' + ICO_C + 'Saturdays 10 AM + 11 AM</span>',
      ICO_P + 'New players only</span>\n              <span>' + ICO_C + 'Every Saturday · 2 slots</span>')
m.rep('            <div class="spl-prog-promo">Enter code <code>FREESESSION</code>',
      '            <div class="spl-slots">\n'
      '              <div class="spl-slots-h">Every Saturday · 2 slots</div>\n'
      '              <div class="spl-slot"><b>10:00 AM</b><span>Birth years 2015 to 2018</span></div>\n'
      '              <div class="spl-slot"><b>11:00 AM</b><span>Players born in 2014 or earlier</span></div>\n'
      '            </div>\n'
      '            <div class="spl-prog-promo">Enter code <code>FREESESSION</code>')
m.rep('The free trial is for players ages 8 to 18 who have never trained at SPL. Sessions run <b>Saturdays at 10 AM and 11 AM</b>.',
      'The free trial is for players who have never trained at SPL. There are 2 slots every Saturday: <b>10:00 AM for birth years 2015 to 2018</b> and <b>11:00 AM for players born in 2014 or earlier</b>.')
m.rep('<span><i></i>Ages 8 to 18</span><span><i></i>Saturdays 10 AM + 11 AM</span>',
      '<span><i></i>Sat 10 AM · Birth years 2015 to 2018</span><span><i></i>Sat 11 AM · Born 2014 or earlier</span>')
m.rep('<span>Ages 8 to 18 · Sat 10 AM + 11 AM</span>', '<span>Every Saturday · 10 AM + 11 AM</span>')

# ---- new program: Athletic Performance Group Training (placed after the Soccer IQ Lab card) ----
card = '''        <article class="spl-prog is-ath">
          <div class="spl-prog-img">
            <img src="''' + BASE + '''site/img/athletic.webp" alt="An SPL coach checks a tablet while a player works on the force plates at Soccer Performance Lab" loading="lazy" decoding="async" width="1100" height="1626" class="pos-ath">
            <span class="spl-prog-tag mint">New · Starts In January</span>
          </div>
          <div class="spl-prog-body">
            <h3>Athletic Performance Group Training</h3>
            <div class="spl-prog-meta">
              <span>''' + ICO_T + '''60 min</span>
              <span>''' + ICO_P + '''Birth years 2012 to 2015</span>
              <span>''' + ICO_C + '''Wednesdays 6:30 PM</span>
            </div>
            <p>A structured 10 week athletic development program following a progressive, soccer specific performance curriculum. Each session is designed to develop strength, speed, agility, explosiveness, and endurance, helping players build the physical foundation needed to perform at a higher level on the field.</p>
            <ul>
              <li>Structured 10 week progressive training curriculum</li>
              <li>Speed, acceleration and change of direction</li>
              <li>Strength, explosiveness and coordination</li>
              <li>Soccer specific movement and athletic development</li>
              <li>Small groups for individualized attention</li>
            </ul>
            <div class="spl-prog-price"><span class="pp-big">$300</span><span class="pp-small">full 10 week program</span></div>
            <div class="spl-prog-foot">
              <a href="''' + ATH + '''" class="spl-btn spl-btn-dark" data-cta="athletic_book"><span class="spl-btn-in">View Schedule &amp; Book <span class="spl-arr">→</span></span></a>
            </div>
          </div>
        </article>

'''
anchor = '''        <article class="spl-prog">
          <div class="spl-prog-img">
            <img src="''' + BASE + '''site/img/little-ballers.webp"'''
m.rep(anchor, card + anchor)
m.rep('          <a href="https://bondsports.co/activity/programs/CO_ED-youth-SOCCER/17212">Little Ballers</a>\n',
      '          <a href="' + ATH + '">Athletic Performance</a>\n          <a href="https://bondsports.co/activity/programs/CO_ED-youth-SOCCER/17212">Little Ballers</a>\n')
m.save()

r = Doc('c/rental.html')
r.rep('Building complete players ages 5 to 18', 'Building complete players ages 6 to 18')
r.rep('          <a href="https://bondsports.co/activity/programs/CO_ED-youth-SOCCER/17212">Little Ballers</a>\n',
      '          <a href="' + ATH + '">Athletic Performance</a>\n          <a href="https://bondsports.co/activity/programs/CO_ED-youth-SOCCER/17212">Little Ballers</a>\n')
r.save()
print('main', len(m.s), 'rental', len(r.s))
