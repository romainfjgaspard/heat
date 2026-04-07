f=open('index.html',encoding='utf-8')
c=f.read()
f.close()

checks = [
  ('Hero eyebrow done', 'SAISON 1961 TERMIN' in c),
  ('Hero Italy pdot done', 'pdot done' in c),
  ('Hero title TERMINE', 'TERMIN\u00c9 !' in c),
  ('Hero Basile 24pts', '24 PTS' in c),
  ('Hero Romain 20pts', '20 PTS' in c),
  ('Standings R3 col', 'R3</th>' in c),
  ('Standings Romain 11pts', '11' in c),
  ('Standings commentary', 'CHAMPION 1961' in c),
  ('nxt-b champion', 'CHAMPIONNAT 1961' in c),
  ('Cal 1961 pts 24', '24 pts' in c),
  ('Cal R3 done', 'cal-card done' in c),
  ('Cal R3 data-race 3', 'data-race="3"' in c),
  ('Cal 1965 block', 'Zandvoort' in c),
  ('Circuits Monza done', 'circ-status-badge done' in c),
  ('News count 3', '3 courses disput' in c),
  ('News Race3 article', 'rh-3' in c),
  ('News 1965 teaser', '1965' in c),
  ('Garage Basile 24', '24 PTS' in c),
  ('Year chip 1965', 'y-chip on">1965' in c),
  ('Circuits subtitle 6', '6 tracés' in c),
  ('Circuits Spain page', 'id="circ-spain"' in c),
  ('Circuits NL page', 'id="circ-netherlands"' in c),
  ('Footer 1965', '1961' in c and '1965' in c),
  ('Modal HTML', 'id="modal-driver"' in c),
  ('Img lightbox', 'id="img-lightbox"' in c),
  ('Modal race recap', 'id="modal-race-recap"' in c),
  ('CSS modal-overlay', 'modal-overlay' in c),
  ('JS openModal', 'openModal' in c),
  ('JS attachZoom', 'attachZoom' in c),
  ('JS calcard click', 'data-race' in c),
  ('Zoomable class', 'zoomable' in c),
]

ok=0
fail=0
for name, result in checks:
    sym = 'OK' if result else 'FAIL'
    if not result: fail += 1
    else: ok += 1
    print(sym, name)

print(f'\n{ok} OK / {fail} FAILED')
