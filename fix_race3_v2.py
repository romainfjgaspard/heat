f=open('index.html',encoding='utf-8')
c=f.read()
f.close()

NL6 = '\n\n\n\n\n\n'
changes = []

def rep(label, old, new):
    global c
    count = c.count(old)
    if count == 1:
        c = c.replace(old, new)
        changes.append(f"{label} OK")
    else:
        changes.append(f"{label}: {count} matches FAIL")

# 1. Hero title
rep("Hero title",
    f'      <div class="hero-title">{NL6}        <span class="fr">Championnat 1961<br><span style="color:var(--gold);">Saison</span></span>{NL6}        <span class="en">1961 Championship<br><span style="color:var(--gold);">Season</span></span>{NL6}      </div>',
    f'      <div class="hero-title">{NL6}        <span class="fr">Championnat 1961<br><span style="color:var(--gold);">TERMINÉ !</span></span>{NL6}        <span class="en">1961 Championship<br><span style="color:var(--gold);">COMPLETE!</span></span>{NL6}      </div>'
)

# 2. Hero Basile 18 → 24pts
rep("Hero Basile pts",
    f'      <div class="hs-card" style="border-color:var(--blue);background:rgba(44,92,232,.08);">{NL6}        <div class="hs-p" style="color:var(--gold);">P1</div>{NL6}        <div class="hs-n" style="color:var(--blue);">Basile</div>{NL6}        <div class="hs-pt">18 PTS · POKE</div>{NL6}      </div>',
    f'      <div class="hs-card" style="border-color:var(--blue);background:rgba(44,92,232,.08);">{NL6}        <div class="hs-p" style="color:var(--gold);">P1</div>{NL6}        <div class="hs-n" style="color:var(--blue);">Basile</div>{NL6}        <div class="hs-pt">24 PTS · POKE 🏆</div>{NL6}      </div>'
)

# 3. Hero Romain 9 → 20pts
rep("Hero Romain pts",
    f'      <div class="hs-card" style="border-color:var(--red);background:rgba(224,40,40,.07);">{NL6}        <div class="hs-p" style="color:var(--mut);">P2</div>{NL6}        <div class="hs-n" style="color:var(--red);">Romain</div>{NL6}        <div class="hs-pt">9 PTS · FERRARI</div>{NL6}      </div>',
    f'      <div class="hs-card" style="border-color:var(--red);background:rgba(224,40,40,.07);">{NL6}        <div class="hs-p" style="color:var(--mut);">P2</div>{NL6}        <div class="hs-n" style="color:var(--red);">Romain</div>{NL6}        <div class="hs-pt">20 PTS · FERRARI</div>{NL6}      </div>'
)

# 4. nxt-b: read full block dynamically
nxt_start = '      <div class="nxt-b">'
nxt_end = '      </div>'
pos_s = c.find(nxt_start)
if pos_s == -1:
    changes.append("nxt-b start not found FAIL")
else:
    # find the end: it's 2 levels deep, </div> at 6 spaces
    # Find end by looking for nxt-cta en closing then </div>
    pos_cta_end = c.find('<div class="nxt-cta en">', pos_s)
    if pos_cta_end == -1:
        changes.append("nxt-b cta en not found FAIL")
        old_nxt = None
    else:
        pos_outer_close = c.find('\n      </div>', pos_cta_end)
        if pos_outer_close == -1:
            changes.append("nxt-b outer close not found FAIL")
            old_nxt = None
        else:
            closing_end = pos_outer_close + len('\n      </div>')
            old_nxt = c[pos_s:closing_end]
    if old_nxt is not None:
        new_nxt = (
        '      <div class="nxt-b" style="border-color:var(--gold);animation:none;box-shadow:0 0 40px rgba(240,190,48,.25);">'
        + NL6 + '        <div>'
        + NL6 + '          <div class="nxt-lbl" style="color:var(--gold);">🏆 CHAMPIONNAT 1961 · TERMINÉ</div>'
        + NL6 + '          <div class="nxt-name">🇮🇹 <span class="fr">Monza · VICTOIRE DE ROMAIN !</span><span class="en">Monza · ROMAIN WINS THE FINALE!</span></div>'
        + NL6 + '          <div class="nxt-circ"><span class="fr">Basile Champion 1961 · 24 pts · Romain 2e · 20 pts</span><span class="en">Basile 1961 Champion · 24 pts · Romain 2nd · 20 pts</span></div>'
        + NL6 + '          <div class="nxt-info fr"><strong style="color:var(--red);">Romain</strong> a tout tenté à Monza — victoire devant les Tifosi en folie ! Mais <strong style="color:var(--blue);">Basile</strong> finit 2e et remporte le titre 1961 avec 24 pts. Rendez-vous en <strong style="color:var(--gold);">1965</strong> !</div>'
        + NL6 + '          <div class="nxt-info en"><strong style="color:var(--red);">Romain</strong> gave it everything at Monza — a win in front of the screaming Tifosi! But <strong style="color:var(--blue);">Basile</strong> finishes 2nd and clinches the 1961 title with 24 pts. See you in <strong style="color:var(--gold);">1965</strong>!</div>'
        + NL6 + '        </div>'
        + NL6 + '        <div class="nxt-cta fr">Basile Champion ! 🏆🥇</div>'
        + NL6 + '        <div class="nxt-cta en">Basile is Champion! 🏆🥇</div>'
        + NL6 + '      </div>'
    )
    if c.count(old_nxt) == 1:
        c = c.replace(old_nxt, new_nxt)
        changes.append("nxt-b champion OK")
    else:
        changes.append(f"nxt-b old block: {c.count(old_nxt)} matches FAIL — block len={len(old_nxt)}")

# 5. Calendar R3 next → done  (note: has a 'class s=' typo? let's check)
# From debug: '...<div class s="cc-name en">Italy</div>' — there's a typo "class s" ?! 
# Wait, that was debug truncation. Let's check the actual cal-card next
pos_cal = c.find('cal-card next"><div class="cc-rn">R3</div>')
if pos_cal == -1:
    changes.append("Cal R3: start not found FAIL")
else:
    end_cal = c.find('</div>\n', pos_cal)
    # Look for the outer closing tag
    end_cal2 = c.find('\n      </div>', pos_cal)
    if end_cal2 == -1:
        changes.append("Cal R3: end not found FAIL")
    else:
        end_cal2 += len('\n      </div>')
        old_cal = c[pos_cal-len('<div class="'):end_cal2]
        new_cal = (
            '<div class="cal-card done" data-race="3"><div class="cc-rn">R3</div><div class="cc-flag">🇮🇹</div>'
            + NL6 + '        <div class="cc-name fr">Italie</div><div class="cc-name en">Italy</div>'
            + NL6 + '        <div class="cc-circ">Monza · Italie</div>'
            + NL6 + '        <div class="cc-winner"><div class="cc-wd" style="background:var(--red);"></div><span class="fr">Vainqueur : Romain</span><span class="en">Winner: Romain</span></div>'
            + NL6 + '        <div class="cc-badge done fr">✅ Terminée</div><div class="cc-badge done en">✅ Completed</div>'
            + NL6 + '      </div>'
        )
        if c.count(old_cal) == 1:
            c = c.replace(old_cal, new_cal)
            changes.append("Cal R3 done OK")
        else:
            # debug: print what we got
            changes.append(f"Cal R3: {c.count(old_cal)} matches for block, start_repr={repr(old_cal[:80])} FAIL")

# 6. Circuits: add Spain + Netherlands after France page
france_close = '  </div>\n\n\n\n\n\n</div>\n\n\n\n\n\n\n\n\n\n\n\n</main>'
if france_close not in c:
    changes.append(f"Circuits end marker FAIL")
else:
    # How many occurrences?
    cnt = c.count(france_close)
    if cnt != 1:
        changes.append(f"Circuits end marker: {cnt} occurrences FAIL")
    else:
        # Insert Spain + Netherlands BEFORE the </div></div></main>
        spain_nl = '''

  <!-- MONTJUÏC (SPAIN 1965) -->
  <div class="circ-page" id="circ-spain">
    <div class="circ-hero">
      <img src="circuit-spain.jpg" alt="Montjuïc" onerror="this.style.display=\'none\';this.nextElementSibling.style.display=\'flex\'">
      <div class="circ-hero-placeholder" style="display:none;">
        <div class="circ-flag-big">🇪🇸</div>
        <div class="circ-ph-txt fr">📸 Déposez circuit-spain.jpg ici</div>
        <div class="circ-ph-txt en">📸 Drop circuit-spain.jpg here</div>
      </div>
    </div>
    <div class="circ-hdr">
      <div class="circ-round-tag"><span class="fr">SAISON 1965 · MANCHE 1</span><span class="en">SEASON 1965 · ROUND 1</span></div>
      <div class="circ-name">Montjuïc</div>
      <div class="circ-location"><span class="fr">Barcelone · Espagne</span><span class="en">Barcelona · Spain</span></div>
      <div class="circ-status-badge next">🔜 <span class="fr">Prochaine course · Manche 1 · 1965</span><span class="en">Next Race · Round 1 · 1965</span></div>
    </div>
    <div class="circ-facts-row">
      <div class="circ-fact"><div class="circ-fact-val">3.8</div><div class="circ-fact-lbl">km</div></div>
      <div class="circ-fact"><div class="circ-fact-val">17</div><div class="circ-fact-lbl"><span class="fr">Virages</span><span class="en">Corners</span></div></div>
      <div class="circ-fact"><div class="circ-fact-val">1933</div><div class="circ-fact-lbl"><span class="fr">Première course</span><span class="en">First race</span></div></div>
      <div class="circ-fact"><div class="circ-fact-val">🇪🇸</div><div class="circ-fact-lbl"><span class="fr">Circuit urbain</span><span class="en">Street circuit</span></div></div>
    </div>
    <div class="circ-desc fr">Perché sur les hauteurs de Barcelone, le circuit de Montjuïc serpente entre les pins et les façades du parc olympique. Ses montées et descentes vertigineuses font de chaque dépassement un pari risqué. Les virages lents du bas du circuit testent la gestion de la chaleur, tandis que les longues montées sollicitent le turbo au maximum. Un tracé spectaculaire pour ouvrir la saison 1965.</div>
    <div class="circ-desc en">Perched above Barcelona, the Montjuïc circuit winds between pine trees and the park's grand facades. Its vertiginous climbs and drops make every overtake a calculated gamble. Slow corners at the bottom test heat management, while the long climbs demand full turbo output. A spectacular stage to open the 1965 season.</div>
  </div>

  <!-- ZANDVOORT (NETHERLANDS 1965) -->
  <div class="circ-page" id="circ-netherlands">
    <div class="circ-hero">
      <img src="circuit-netherlands.jpg" alt="Zandvoort" onerror="this.style.display=\'none\';this.nextElementSibling.style.display=\'flex\'">
      <div class="circ-hero-placeholder" style="display:none;">
        <div class="circ-flag-big">🇳🇱</div>
        <div class="circ-ph-txt fr">📸 Déposez circuit-netherlands.jpg ici</div>
        <div class="circ-ph-txt en">📸 Drop circuit-netherlands.jpg here</div>
      </div>
    </div>
    <div class="circ-hdr">
      <div class="circ-round-tag"><span class="fr">SAISON 1965 · MANCHE 2</span><span class="en">SEASON 1965 · ROUND 2</span></div>
      <div class="circ-name">Zandvoort</div>
      <div class="circ-location"><span class="fr">Hollande du Nord · Pays-Bas</span><span class="en">North Holland · Netherlands</span></div>
      <div class="circ-status-badge upcoming">🔒 <span class="fr">À venir · Manche 2 · 1965</span><span class="en">Upcoming · Round 2 · 1965</span></div>
    </div>
    <div class="circ-facts-row">
      <div class="circ-fact"><div class="circ-fact-val">4.2</div><div class="circ-fact-lbl">km</div></div>
      <div class="circ-fact"><div class="circ-fact-val">14</div><div class="circ-fact-lbl"><span class="fr">Virages</span><span class="en">Corners</span></div></div>
      <div class="circ-fact"><div class="circ-fact-val">1948</div><div class="circ-fact-lbl"><span class="fr">Première course</span><span class="en">First race</span></div></div>
      <div class="circ-fact"><div class="circ-fact-val">🇳🇱</div><div class="circ-fact-lbl"><span class="fr">Dunes côtières</span><span class="en">Coastal dunes</span></div></div>
    </div>
    <div class="circ-desc fr">Niché dans les dunes de la côte hollandaise, Zandvoort est une leçon d'humilité pour tout pilote qui ose sous-estimer le vent marin. Ses virages en dévers — notamment le fameux Tarzanbocht — forcent des trajectoires inattendues où les carrosseries, turbos et pneus sont mis à rude épreuve. La fin de saison 1965 se décidera ici, dans le sable et le vent de la mer du Nord.</div>
    <div class="circ-desc en">Nestled in the coastal dunes of Holland, Zandvoort is a humbling reminder of what a sea breeze can do to a racing car. Its banked corners — notably the famous Tarzanbocht — force unconventional lines where body, turbo and tyre upgrades are pushed to the limit. The 1965 season finale will be settled here in the sand and North Sea wind.</div>
  </div>

'''
        c = c.replace(france_close, spain_nl + france_close)
        changes.append("Circuits Spain+Netherlands OK")

open('index.html','w',encoding='utf-8').write(c)

print('=== RESULTS ===')
ok = sum(1 for x in changes if 'OK' in x)
fail = sum(1 for x in changes if 'FAIL' in x)
for x in changes:
    print(f"  {'OK' if 'OK' in x else 'FAIL'} {x}")
print(f'{ok} OK / {fail} FAIL / {len(changes)} total')
