"""v11 (Dec 9): local SEO pass. Keyword lines in the H1s, extra FAQ answers, rental FAQ, FAQ structured data."""
import io, re, json, html
def rd(p): return io.open(p, encoding='utf-8').read()
def wr(p, s): io.open(p, 'w', encoding='utf-8').write(s)
def rep(s, a, b, n=1):
    c = s.count(a); assert c == n, 'expected %d found %d: %r' % (n, c, a[:70]); return s.replace(a, b)

FOOT_OLD = 'in a safe, structured, motivating environment on Long Island, New York.</p>'
FOOT_NEW = 'in a safe, structured, motivating environment on Long Island, New York.</p>\n          <p class="spl-ft-loc">Indoor youth soccer training and field rental at 1 Shore Rd, Glenwood Landing, Nassau County, NY.</p>'

def faq_item(q, a):
    return '          <div class="spl-faq-item"><button class="spl-faq-q" type="button" aria-expanded="false">%s<span class="spl-faq-ico" aria-hidden="true"></span></button><div class="spl-faq-a"><p>%s</p></div></div>\n' % (q, a)

def faq_ld(s):
    items = re.findall(r'<button class="spl-faq-q"[^>]*>(.*?)<span class="spl-faq-ico".*?<div class="spl-faq-a"><p>(.*?)</p></div>', s, flags=re.S)
    assert items
    def clean(t): return html.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', t))).strip()
    data = {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": clean(q), "acceptedAnswer": {"@type": "Answer", "text": clean(a)}} for q, a in items]}
    return '  <script type="application/ld+json">' + json.dumps(data, ensure_ascii=False) + '</script>\n', len(items)

# ================= MAIN =================
m = rd('c/main.html')
m = rep(m, '<h1 class="spl-display">Developing<br> The Modern <span class="spl-o">Player.</span></h1>',
        '<h1 class="spl-display"><span class="spl-h1-kw">Youth Soccer Training · Long Island, NY</span>Developing<br> The Modern <span class="spl-o">Player.</span></h1>')
m = rep(m, '<b>Youth soccer training for ages 6 to 18 on Long Island, New York.</b>',
        '<b>Indoor soccer training for kids and teens ages 6 to 18 on Long Island, New York.</b>')
m = rep(m, '<p>Five ways to train at SPL. Prices are right here, booking takes a few taps. New to us? Start with the free trial.</p>',
        '<p>Five ways to train at SPL: group soccer training, soccer classes for kids, athletic performance and private 1 on 1 sessions. Prices are right here, booking takes a few taps. New to us? Start with the free trial.</p>')
m = rep(m, '<span class="spl-prog-tag white">Mini Ballers</span>', '<span class="spl-prog-tag white">Soccer For Kids · Ages 6 To 8</span>')
m = rep(m, '<p>Not babysitting with a ball. Coordination, comfort on the ball and confidence, taught by professional coaches in a safe indoor space.',
        '<p>Not babysitting with a ball. Indoor soccer classes for 6, 7 and 8 year olds: coordination, comfort on the ball and confidence, taught by professional coaches in a safe indoor space.')
m = rep(m, '<h3>Private Training</h3>', '<h3>Private Soccer Training</h3>')
m = rep(m, '<p>A tech lab and a full indoor turf field under one roof at 1 Shore Rd, Glenwood Landing.',
        '<p>An indoor soccer facility with a tech lab and a turf field under one roof at 1 Shore Rd, Glenwood Landing, NY.')
m = rep(m, '<p>We are on the North Shore of Long Island in Glenwood Landing, a few miles past the Queens border. Free parking right at the door.</p>',
        '<p>We are on the North Shore of Long Island in Glenwood Landing, Nassau County, a few miles past the Queens border. Glen Head, Sea Cliff, Glen Cove, Roslyn and Port Washington are close by. Free parking right at the door.</p>')
m = rep(m, FOOT_OLD, FOOT_NEW)
m = rep(m, '<a href="#why">Why SPL</a><a href="/facility-rental">Facility Rental</a>', '<a href="#why">Why SPL</a><a href="/facility-rental">Facility Rental</a><a href="/clubrental">Club Rental</a>')
new_faq = ''.join([
    faq_item('Do you have soccer classes for kids ages 6 to 8?',
             'Yes. <b>Mini Ballers</b> is our soccer program for kids ages 6 to 8. 60 minutes every Saturday at 9 AM on indoor turf, built around coordination, comfort on the ball and confidence. $50 per session or $200 for a 4 pack.'),
    faq_item('Do you offer private 1 on 1 soccer training?',
             'Yes. Private soccer training is 60 minutes with one coach and the full lab, by appointment, for ages 8 to 18. <b>$150 per session</b>, booked online through our Bond Sports page.'),
    faq_item('How much does soccer training at SPL cost?',
             'Soccer IQ Lab group training starts at <b>$50 per session</b> (4 pack $220, 8 pack $400). Mini Ballers is $50 per session or $200 for a 4 pack. Athletic Performance is $300 for 5 sessions, $550 for 10 and $1,000 for 20. Private training is $150 for 60 minutes. The first session is free for new players with the code FREESESSION, and a second child trains for 15% less on every session pack.'),
    faq_item('Is the training indoors, also in winter?',
             'Yes. Everything happens indoors on climate controlled turf at our facility in Glenwood Landing, so winter and bad weather are not a problem.'),
    faq_item('Where on Long Island is Soccer Performance Lab?',
             'At <b>1 Shore Rd, Glenwood Landing, NY 11547</b>, on the North Shore of Nassau County. Glen Head, Sea Cliff, Glen Cove, Roslyn and Port Washington are close by, and the Queens border is a few miles away. Free parking on site.'),
    faq_item('Can teams or private groups rent the indoor soccer field?',
             'Yes. The indoor turf field rents for $150 per hour and can be booked online. Clubs and teams can also book 60 minute sessions with our Tech Lab. See <a href="/facility-rental">Facility Rental</a> and <a href="/clubrental">Club Rental</a>.'),
])
anchor = '<button class="spl-faq-q" type="button" aria-expanded="false">Can I watch the session?'
i = m.index(anchor); j = m.index('\n', i) + 1
m = m[:j] + new_faq + m[j:]
m = re.sub(r'  <script type="application/ld\+json">.*?</script>\n', '', m, flags=re.S)
ld, n = faq_ld(m)
m = rep(m, '  <!-- ===== FINAL CTA ===== -->', ld + '  <!-- ===== FINAL CTA ===== -->')
wr('c/main.html', m); print('main faq items', n)

# ================= RENTAL =================
r = rd('c/rental.html')
r = rep(r, '      <span class="spl-eyebrow">Facility Rental · Glenwood Landing, Long Island</span>\n      <h1 class="spl-display">Rent <span class="spl-o">The Lab.</span></h1>',
        '      <h1 class="spl-display"><span class="spl-h1-kw">Indoor Soccer Field Rental · Long Island, NY</span>Rent <span class="spl-o">The Lab.</span></h1>')
r = rep(r, '<p>Rent our indoor soccer facility for independent training, small sided games, team practices, or recurring club training sessions.</p>',
        '<p>Rent our indoor soccer facility for independent training, small sided games, team practices, or recurring club training sessions. Indoor turf field rental by the hour in Glenwood Landing, Nassau County, a few miles past the Queens border.</p>')
r = rep(r, '<span class="spl-eyebrow mint">Facility Overview</span>', '<span class="spl-eyebrow mint">Indoor Soccer Facility Overview</span>')
r = rep(r, FOOT_OLD, FOOT_NEW)
r = rep(r, '<a href="/#why">Why SPL</a><a href="#spl-top">Facility Rental</a>', '<a href="/#why">Why SPL</a><a href="#spl-top">Facility Rental</a><a href="/clubrental">Club Rental</a>')
rfaq = '''  <!-- ===== RENTAL FAQ ===== -->
  <section class="spl-sec spl-faq" id="faq">
    <div class="spl-wrap">
      <div class="spl-faq-grid">
        <div class="spl-faq-side spl-reveal-l">
          <div class="spl-sec-head">
            <span class="spl-eyebrow mint">Rental Questions</span>
            <h2 class="spl-display">Before You <span class="spl-m">Rent.</span></h2>
            <p>Prices, field size and how booking works. Anything else? Email us at info@soccerperformancelabinc.com.</p>
          </div>
          <a href="https://bondsports.co/online-rentals/organization/659/portal/804?duration=60&amp;view=list&amp;productId=191369" class="spl-btn spl-btn-primary" data-cta="rental_faq_book"><span class="spl-btn-in">Book Field Rental <span class="spl-arr">→</span></span></a>
        </div>
        <div class="spl-faq-list spl-reveal-r" id="splFaq">
''' + ''.join([
    faq_item('How much does it cost to rent the indoor soccer field?',
             '<b>$150 per hour</b> for the open field, booked directly online. The full facility, open field plus Tech Lab with an SPL coach running the stations, is <b>$450 per hour</b>.'),
    faq_item('How big is the field?',
             'The turf field is 40 x 55 ft and set up for 4v4. The training area is about 102 ft 10 in x 49 ft 6 in, and the whole facility is about 4,700 sq ft.'),
    faq_item('What is included in an open field rental?',
             'Private use of the indoor 4v4 turf field and the soccer goals. Balls, cones, a coach and the Tech Lab stations are not part of the open field rental, so bring your own equipment.'),
    faq_item('How do I book a field rental?',
             'Open field rentals are booked online through Bond Sports. Pick a free time slot and check out. For the full facility or a team rental, send the inquiry form on this page.'),
    faq_item('Can clubs and teams rent on a regular basis?',
             'Yes. One time, weekly and seasonal rentals are possible. Clubs and teams can also book 60 minute sessions with Tech Lab support or a fully SPL led training. See <a href="/clubrental">Club Rental</a>.'),
    faq_item('Where is the facility?',
             'At <b>1 Shore Rd, Glenwood Landing, NY 11547</b>, on the North Shore of Nassau County, Long Island, a few miles past the Queens border. The facility is on the 3rd floor and there is free parking on site.'),
]) + '''        </div>
      </div>
    </div>
  </section>

'''
r = re.sub(r'  <!-- ===== RENTAL FAQ ===== -->.*?(?=  <!-- ===== FOOTER ===== -->)', '', r, flags=re.S)
ld, n = faq_ld(rfaq)
r = rep(r, '  <!-- ===== FOOTER ===== -->', rfaq + ld + '  <!-- ===== FOOTER ===== -->')
wr('c/rental.html', r); print('rental faq items', n)

# ================= CLUB GENERATOR =================
k = rd('mk_club.py')
k = rep(k, """footer = rep(footer, '<a href="#spl-top">Facility Rental</a>', '<a href="/facility-rental">Facility Rental</a><a href="#spl-top">Club Rental</a>')""",
        """footer = rep(footer, '<a href="#spl-top">Facility Rental</a><a href="/clubrental">Club Rental</a>', '<a href="/facility-rental">Facility Rental</a><a href="#spl-top">Club Rental</a>')""")
k = rep(k, """footer = between(r, '  <!-- ===== FOOTER ===== -->', '  <!-- ===== STICKY MOBILE CTA ===== -->')""",
        """footer = between(r, '  <!-- ===== FOOTER ===== -->', '  <!-- ===== STICKY MOBILE CTA ===== -->')\nfooter = footer.replace('/#faq', '/#faq')""")
k = rep(k, """      <span class="spl-eyebrow">Club Rental · Glenwood Landing, Long Island</span>
      <h1 class="spl-display">Your Club.<br> <span class="spl-o">Our Lab.</span></h1>
      <p>A dedicated indoor training environment for soccer clubs, teams and organizations. 60 minute sessions with Tech Lab stations and SPL coaching support.</p>""",
        """      <h1 class="spl-display"><span class="spl-h1-kw">Club And Team Soccer Training · Long Island, NY</span>Your Club.<br> <span class="spl-o">Our Lab.</span></h1>
      <p>A dedicated indoor soccer training facility for clubs, teams and organizations in Glenwood Landing, Nassau County. 60 minute sessions with Tech Lab stations and SPL coaching support.</p>""")
wr('mk_club.py', k)
