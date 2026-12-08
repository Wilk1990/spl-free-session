import io, os
REMOTE='https://wilk1990.github.io/spl-free-session/'; LOCAL='http://127.0.0.1:8765/spl-free-session/'
css=io.open('c/styles.css',encoding='utf-8').read(); js=io.open('c/script.js',encoding='utf-8').read()
HEAD='''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>%s</title>
<meta name="description" content="%s">
<meta name="robots" content="noindex">
<meta name="theme-color" content="#0A0A0A">
<style>html,body{margin:0;padding:0}</style>
<style>
%s
</style></head><body>
'''
TAIL='\n<script>\n%s\n</script></body></html>\n'
pages={'main':('index','Soccer Performance Lab | Youth Soccer Training in Glenwood Landing, NY','Youth soccer training for ages 6 to 18 on Long Island, New York. 5 players per coach, 1,500+ touches per session, pro level coaches. Book a free trial session.'),
 'rental':('rental-index','Facility Rental | Soccer Performance Lab, Glenwood Landing NY','Rent the indoor soccer facility at Soccer Performance Lab in Glenwood Landing, NY.'),
 'club':('club-index','Club Rental | Soccer Performance Lab, Glenwood Landing NY','Club training partnerships at Soccer Performance Lab in Glenwood Landing, NY. 60 minute sessions, two coaching options, price on request.')}
os.makedirs('dist',exist_ok=True)
for k,(name,title,desc) in pages.items():
    body=io.open('c/%s.html'%k,encoding='utf-8').read()
    full=HEAD%(title,desc,css)+body+TAIL%js
    io.open('dist/%s.html'%name,'w',encoding='utf-8').write(full)
    loc=full.replace(REMOTE,LOCAL).replace('href="/#','href="/spl4/dist/local-main.html#').replace('href="/"','href="/spl4/dist/local-main.html"').replace('href="/facility-rental"','href="/spl4/dist/rental-index.html"').replace('href="/clubrental"','href="/spl4/dist/club-index.html"')
    io.open('dist/local-%s.html'%k,'w',encoding='utf-8').write(loc)
    print(k,len(body),'em dashes',body.count('—'))
