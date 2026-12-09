"""Builds c/club.html (the /clubrental page) from the rental page shell plus the Club Partnership PDF content."""
import io
BASE = 'https://wilk1990.github.io/spl-free-session/'
r = io.open('c/rental.html', encoding='utf-8').read()

def between(s, a, b):
    i = s.index(a); j = s.index(b, i)
    return s[i:j]

head = r[:r.index('  <!-- ===== RENTAL HERO ===== -->')]
layout = between(r, '  <!-- ===== LAYOUT ===== -->', '  <!-- ===== GALLERY ===== -->')
footer = between(r, '  <!-- ===== FOOTER ===== -->', '  <!-- ===== STICKY MOBILE CTA ===== -->')

def rep(s, a, b, n=1):
    c = s.count(a); assert c == n, 'expected %d found %d: %r' % (n, c, a[:60]); return s.replace(a, b)

# ---- head / nav ----
head = rep(head, 'FACILITY RENTAL PAGE (HTML BLOCK)', 'CLUB RENTAL PAGE /clubrental (HTML BLOCK)')
head = rep(head, '<a href="#spl-top" class="is-active">Facility Rental</a>', '<a href="/facility-rental">Facility Rental</a>', 2)
head = rep(head, '<a href="https://bondsports.co/activity/programs/CO_ED-youth-SOCCER/17220" class="spl-btn spl-btn-primary spl-btn-sm"><span class="spl-btn-in">Book Free Session</span></a>',
           '<a href="#inquiry" class="spl-btn spl-btn-primary spl-btn-sm"><span class="spl-btn-in">Club Inquiry</span></a>')
head = rep(head, '<a href="https://bondsports.co/activity/programs/CO_ED-youth-SOCCER/17220" class="spl-btn spl-btn-primary"><span class="spl-btn-in">Book Free Session</span></a>',
           '<a href="#inquiry" class="spl-btn spl-btn-primary"><span class="spl-btn-in">Club Inquiry</span></a>')
# ---- footer ----
footer = rep(footer, '<a href="#spl-top">Facility Rental</a><a href="/clubrental">Club Rental</a>', '<a href="/facility-rental">Facility Rental</a><a href="#spl-top">Club Rental</a>')

def img(name, alt, w, h, eager=False):
    return '<img src="%ssite/img/club/%s.webp" alt="%s" %sdecoding="async" width="%d" height="%d">' % (BASE, name, alt, '' if eager else 'loading="lazy" ', w, h)

body = '''  <!-- ===== CLUB HERO ===== -->
  <section class="spl-rhero spl-chero" id="hero">
    <div class="spl-rhero-bg">''' + img('empty-wide', 'The empty indoor turf at Soccer Performance Lab with the goal, the Cognicage and training equipment', 1920, 1280, True).replace('decoding', 'fetchpriority="high" decoding') + '''</div>
    <div class="spl-wrap">
      <h1 class="spl-display"><span class="spl-h1-kw"><span>Club And Team Soccer Training <i>· Long Island, NY</i></span></span> Your Club.<br> <span class="spl-o">Our Lab.</span></h1>
      <p>A dedicated indoor soccer training facility for clubs, teams and organizations in Glenwood Landing, Nassau County. 60 minute sessions with Tech Lab stations and SPL coaching support.</p>
      <div class="spl-hero-cta">
        <a href="#inquiry" class="spl-btn spl-btn-primary" data-cta="club_hero_inquiry"><span class="spl-btn-in">Request Club Rental <span class="spl-arr">→</span></span></a>
        <a href="#options" class="spl-btn spl-btn-dark"><span class="spl-btn-in">See Both Options</span></a>
      </div>
    </div>
  </section>

  <!-- ===== FACTS ===== -->
  <div class="spl-cfacts">
    <div class="spl-wrap">
      <div class="spl-cfacts-in">
        <div><b>60 Min</b><span>Per session</span></div>
        <div><b>16 Players</b><span>Maximum per session</span></div>
        <div><b>2 Options</b><span>Club led or SPL led</span></div>
        <div><b>On Request</b><span>Pricing and dates</span></div>
      </div>
    </div>
  </div>

  <!-- ===== FORMAT ===== -->
  <section class="spl-sec" id="format">
    <div class="spl-wrap">
      <div class="spl-cintro">
        <div class="spl-reveal-l">
          <span class="spl-eyebrow">Team Partnership</span>
          <h2 class="spl-display">Built For Clubs<br> And <span class="spl-o">Teams.</span></h2>
          <p>For soccer clubs, teams and organizations that want a dedicated indoor training environment. Pricing and availability depend on your requirements, frequency and preferred time slots.</p>
        </div>
        <div class="spl-cintro-cols spl-reveal-r">
          <div>
            <h4>Rental formats</h4>
            <ul class="spl-rlist"><li>One time team rentals</li><li>Recurring weekly rentals</li><li>Seasonal training arrangements</li><li>Customized rental schedules</li></ul>
          </div>
          <div>
            <h4>Partnership format</h4>
            <ul class="spl-rlist"><li>Exclusive access to the designated training areas and available stations</li><li>Soccer IQ Lab technology and standard SPL training equipment included</li><li>Sessions scheduled by mutual agreement, subject to availability</li></ul>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- ===== OPTIONS ===== -->
  <section class="spl-sec spl-facvid" id="options">
    <div class="spl-wrap">
      <div class="spl-sec-head spl-reveal">
        <span class="spl-eyebrow">Two Partnership Options</span>
        <h2 class="spl-display">Choose Your<br> <span class="spl-o">Coaching Level.</span></h2>
        <p>Choose the level of coaching support that best fits your club. Both options run as 60 minute sessions.</p>
      </div>
      <div class="spl-ropts spl-copts spl-reveal spl-stagger">
        <article class="spl-ropt is-main">
          <h3 class="spl-ropt-h"><span>01</span>Club Led Training</h3>
          <div class="spl-ropt-sub">+ Tech Lab Support</div>
          <p>Your coach leads the session. One SPL coach / tech operator assists with the Tech Lab.</p>
          <div class="spl-rprice is-req"><b>On Request</b><span>Price per 60 minute session</span></div>
          <ul class="spl-rlist">
            <li>One SPL coach / technology operator on site</li>
            <li>Assistance with setup, operation, and rotation through Tech Lab stations</li>
            <li>Access to designated facility areas, equipment, and available technology</li>
            <li>Club provides the lead coach, training plan, and on field instruction</li>
            <li>Club remains responsible for player supervision and safety</li>
          </ul>
          <div class="spl-ropt-foot"><a href="#inquiry" class="spl-btn spl-btn-primary" data-cta="club_option_1" data-pick="1"><span class="spl-btn-in">Request Option 1 <span class="spl-arr">→</span></span></a></div>
        </article>
        <article class="spl-ropt is-main">
          <h3 class="spl-ropt-h"><span>02</span>Full Service Training</h3>
          <div class="spl-ropt-sub">SPL Led Session</div>
          <p>Two SPL coaches plan, lead, and operate the full training session.</p>
          <div class="spl-rprice is-req"><b>On Request</b><span>Price per 60 minute session</span></div>
          <ul class="spl-rlist">
            <li>Two SPL coaches lead and operate the training session</li>
            <li>SPL organizes the session flow, drills, and Tech Lab rotations</li>
            <li>Integrated technical, cognitive, and physical training activities</li>
            <li>Access to designated facility areas, equipment, and available technology</li>
            <li>Club coordinates player group and development priorities with SPL</li>
          </ul>
          <div class="spl-ropt-foot"><a href="#inquiry" class="spl-btn spl-btn-primary" data-cta="club_option_2" data-pick="2"><span class="spl-btn-in">Request Option 2 <span class="spl-arr">→</span></span></a></div>
        </article>
      </div>
      <div class="spl-cboth spl-reveal">
        <h4>Both options include</h4>
        <ul>
          <li>Balls, cones, rebounders, goals, and available performance stations</li>
          <li>Basic performance feedback and available data, where supported</li>
          <li>Maximum capacity of 16 players per session</li>
        </ul>
        <p>Training activities and station availability may vary by group size and session needs.</p>
      </div>
    </div>
  </section>

''' + layout.replace('<section class="spl-sec spl-facvid" id="layout">', '<section class="spl-sec" id="layout">') + '''  <!-- ===== GALLERY ===== -->
  <section class="spl-sec spl-facvid" id="gallery">
    <div class="spl-wrap">
      <div class="spl-sec-head spl-reveal">
        <span class="spl-eyebrow">Inside Soccer Performance Lab</span>
        <h2 class="spl-display">See The Space<br> Before You <span class="spl-o">Book It.</span></h2>
        <p>Designated turf, shooting, and technology areas for club development sessions.</p>
      </div>
      <div class="spl-facvid-frame spl-rvid spl-reveal">
        <video class="spl-autovid" muted playsinline loop preload="none" poster="''' + BASE + '''site/video/facility2-poster.jpg" data-src="''' + BASE + '''site/video/facility2.mp4" aria-label="Video tour of the empty Soccer Performance Lab facility"></video>
        <span class="spl-reel-chip"><i></i>Facility tour · 1 Shore Rd, Glenwood Landing</span>
      </div>
      <div class="spl-cgal spl-reveal">
        <figure class="big">''' + img('empty-wide', 'Empty indoor turf with the goal, the Cognicage and training equipment', 1920, 1280) + '''</figure>
        <figure class="wide">''' + img('empty-shooting', 'Shooting station with the numbered target wall', 1600, 1066) + '''</figure>
        <figure>''' + img('empty-cage', 'The Cognicage dome with the rebound boards', 854, 854) + '''</figure>
        <figure>''' + img('empty-saq', 'Speed, Agility, Quickness station', 496, 496) + '''</figure>
        <figure>''' + img('empty-multiskill', 'Multi Skill Station lane with poles and nets', 496, 496) + '''</figure>
        <figure>''' + img('empty-gear', 'Training mannequins, balls and equipment on the turf', 496, 496) + '''</figure>
      </div>
    </div>
  </section>

  <!-- ===== HOW IT WORKS ===== -->
  <section class="spl-sec" id="how">
    <div class="spl-wrap">
      <div class="spl-chow">
        <div class="spl-reveal-l">
          <span class="spl-eyebrow">How The Partnership Works</span>
          <h2 class="spl-display">One Session.<br> <span class="spl-o">Three Steps.</span></h2>
          <div class="spl-steps">
            <div class="spl-step"><div class="spl-step-n">01</div><div><h4>Arrival &amp; session setup</h4><p>Players enter the designated training areas. Coaches prepare the stations and equipment.</p></div></div>
            <div class="spl-step"><div class="spl-step-n">02</div><div><h4>Training &amp; station rotations</h4><p>Players work through technical tasks and available scanning, reaction, decision making, shooting, and agility stations based on the agreed session format.</p></div></div>
            <div class="spl-step"><div class="spl-step-n">03</div><div><h4>Feedback &amp; wrap up</h4><p>Coaches provide session observations and available technology based feedback.</p></div></div>
          </div>
        </div>
        <div class="spl-reveal-r">
          <div class="spl-cact">
            <figure>''' + img('action-techlab', 'A player and coach at a reaction light wall in the Tech Lab', 650, 650) + '''<figcaption>Tech Lab station</figcaption></figure>
            <figure>''' + img('action-coached', 'A coach demonstrates a drill in front of the goal while players watch', 644, 644) + '''<figcaption>Coached technical repetitions</figcaption></figure>
            <figure>''' + img('action-cage', 'A player working on the ball inside the rebound board ring', 650, 650) + '''<figcaption>Station based work</figcaption></figure>
            <figure>''' + img('action-field', 'A player strikes the ball on the open field', 650, 650) + '''<figcaption>On field player development</figcaption></figure>
          </div>
          <p class="spl-cnote">Training stations and on field work can be combined to suit each club's objectives.</p>
        </div>
      </div>
    </div>
  </section>

  <!-- ===== WHY SPL ===== -->
  <section class="spl-sec spl-facvid" id="why">
    <div class="spl-wrap">
      <div class="spl-sec-head spl-reveal">
        <span class="spl-eyebrow mint">Why Soccer Performance Lab</span>
        <h2 class="spl-display">What Your Team<br> <span class="spl-m">Gets Here.</span></h2>
        <p>A club partnership designed to complement regular team training with high repetition technical work, game realistic decisions, and measurable player development.</p>
      </div>
      <div class="spl-cwhy spl-reveal spl-stagger">
        <article><span>01</span><h4>More quality repetitions</h4><p>Purpose built stations increase ball involvement and focused practice. Actual volume varies by session format and group.</p></article>
        <article><span>02</span><h4>Train the brain and the ball</h4><p>Scanning, reaction, decision making, first touch, passing, and finishing are challenged together, helping players practice executing skills under pressure.</p></article>
        <article><span>03</span><h4>Technology with a purpose</h4><p>Professional grade tools provide feedback on metrics such as speed, accuracy, reaction time, and consistency, where supported by the station and session.</p></article>
        <article><span>04</span><h4>Visible player development</h4><p>Structured coaching feedback, testing, benchmarking, and individual KPIs help identify strengths, development priorities, and progress over time.</p></article>
        <article><span>05</span><h4>A complement to club training</h4><p>Focused station work adds targeted individual development to the tactical and team based work players receive at their clubs.</p></article>
        <article class="hl"><span>06</span><h4>Tailored to your team's goals</h4><p>Every session can be adapted to the specific goals, age group, ability level, and development priorities of the team. Whether the focus is scanning, decision making, technical execution, speed, or finishing, SPL and the club can align the training stations and coaching approach with the team's objectives.</p></article>
      </div>
      <div class="spl-cdiff spl-reveal"><b>What makes the approach different</b><span>Structured stations + game based scenarios + live coaching feedback + measurable performance indicators, all integrated into one training environment.</span></div>
    </div>
  </section>

  <!-- ===== GUIDELINES ===== -->
  <section class="spl-sec" id="guidelines">
    <div class="spl-wrap">
      <div class="spl-cguide-grid">
        <div class="spl-reveal-l">
          <span class="spl-eyebrow">Partnership Guidelines</span>
          <h2 class="spl-display">Good To Know<br> Before You <span class="spl-o">Book.</span></h2>
          <p>Before the first session, confirm group size, age range, objectives, and preferred dates. The final station flow is coordinated with the club and SPL staff.</p>
        </div>
        <div class="spl-cguide spl-reveal-r">
          <div><b>Scheduling</b><span>By request, on mutually agreed dates and times.</span></div>
          <div><b>Supervision</b><span>Club provides a responsible representative and remains responsible for player supervision and safety.</span></div>
          <div><b>Cancellation</b><span>Sessions are non refundable. Rescheduling may be possible if an alternative unbooked slot is available. No shows count as used.</span></div>
          <div><b>Payment</b><span>Due before the program start.</span></div>
          <div><b>Waivers</b><span>SPL will provide participant waivers for signature.</span></div>
          <div><b>Pricing</b><span>On request. Send the inquiry below and SPL will get back to you with a quote.</span></div>
        </div>
      </div>
    </div>
  </section>

  <!-- ===== INQUIRY ===== -->
  <section class="spl-sec spl-facvid" id="inquiry">
    <div class="spl-wrap">
      <div class="spl-rform-grid">
        <div class="spl-reveal-l">
          <span class="spl-eyebrow">Club Rental Inquiry</span>
          <h2 class="spl-display" style="margin-top:18px">Request Your<br> <span class="spl-o">Club Session.</span></h2>
          <p style="font-size:17px;color:var(--text-soft);margin-top:20px;line-height:1.65">Tell us about your team and pick the option that fits. Pricing and availability depend on your requirements, frequency and preferred time slots.</p>
          <ul class="spl-rlist"><li>Option 1: Club Led Training + Tech Lab Support</li><li>Option 2: Full Service SPL Led Training</li><li>Up to 16 players per session</li><li>Price on request</li></ul>
          <p class="spl-cmail">Prefer email? Write to <a href="mailto:info@soccerperformancelabinc.com">info@soccerperformancelabinc.com</a></p>
        </div>
        <form class="spl-rform spl-reveal-r" id="splRentalForm" data-kind="Club Rental Inquiry (page /clubrental)" novalidate>
          <label>Full name<input name="name" data-label="Full name" autocomplete="name" required></label>
          <label>Club / organization name<input name="club" data-label="Club / organization" autocomplete="organization"></label>
          <label>Email address<input name="email" data-label="Email" type="email" autocomplete="email" required></label>
          <label>Phone number<input name="phone" data-label="Phone" type="tel" autocomplete="tel"></label>
          <label class="full">Which option are you interested in?<select name="option" data-label="Partnership option"><option value="Option 1: Club Led Training + Tech Lab Support">Option 1: Club Led + Tech Lab</option><option value="Option 2: Full Service SPL Led Training">Option 2: Full Service SPL Led</option><option value="Not sure yet">Not sure yet, please advise</option></select></label>
          <label>Age group<input name="age" data-label="Age group" placeholder="e.g. U12"></label>
          <label>Number of players<input name="players" data-label="Number of players" type="number" min="1" max="16" inputmode="numeric" placeholder="Up to 16"></label>
          <label>Preferred days &amp; times<input name="times" data-label="Preferred days and times" placeholder="e.g. Tuesdays after 6 PM"></label>
          <label>How often?<select name="frequency" data-label="Frequency"><option>One time</option><option>Weekly</option><option>Seasonal</option><option>Other</option></select></label>
          <label class="full">Your message<textarea name="info" data-label="Message" placeholder="Goals, questions, anything we should know"></textarea></label>
          <button type="submit" class="spl-btn spl-btn-primary full"><span class="spl-btn-in">Send Club Inquiry <span class="spl-arr">→</span></span></button>
          <div class="spl-rform-msg full" id="splRentalOk" role="status" aria-live="polite" hidden></div>
        </form>
      </div>
    </div>
  </section>

'''

sticky = '''  <!-- ===== STICKY MOBILE CTA ===== -->
  <div class="spl-sticky" id="splSticky">
    <div class="spl-sticky-txt"><b>Club Rental</b><span>2 options · price on request</span></div>
    <a href="#inquiry" class="spl-btn spl-btn-primary" data-cta="club_sticky"><span class="spl-btn-in">Send Inquiry</span></a>
  </div>

</div>
'''
out = head + body + footer + sticky
assert '$' not in body and '—' not in out
io.open('c/club.html', 'w', encoding='utf-8').write(out)
print('club', len(out))
