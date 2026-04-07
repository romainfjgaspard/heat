#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Big update script:
1. Race 3 (Italy/Monza) results — Romain wins with 2pt bonus (P1=9+2=11pts)
2. Hero section → championship finale, Romain champion
3. Standings table → final standings after Race 3
4. Calendar → R3 Italy done
5. News → Race 3 article
6. Circuits → Monza done
7. Garage → final standings update
8. Garage lightbox feature (click card to enlarge)
9. Car image zoom feature
10. Calendar rec click feature
11. 1965 Tunnel Vision championship block (Spain + Netherlands)
"""

fpath = r"c:\Users\rgaspard\Documents\Perso\heat\index.html"
with open(fpath, encoding="utf-8") as f:
    content = f.read()

changes = []

def do_replace(label, old, new):
    count = content.count(old)
    if count == 1:
        return content.replace(old, new), f"{label} ✅"
    else:
        return content, f"{label}: {count} matches ❌"

# ============================================================
# 1. HERO — Championship over, Romain champion
# ============================================================

# Progress bar: Italy next → done
old = '<span class="pdot next"></span><span class="fr">🇮🇹 Italie</span><span class="en">🇮🇹 Italy</span>'
new = '<span class="pdot done"></span><span class="fr">🇮🇹 Italie</span><span class="en">🇮🇹 Italy</span>'
content, msg = do_replace("Hero Italy pdot done", old, new); changes.append(msg)

# Hero eyebrow: SAISON EN COURS → TERMINÉ
old = '<div class="hero-ey"><span class="fr">🏁 SAISON EN COURS</span><span class="en">🏁 SEASON IN PROGRESS</span></div>'
new = '<div class="hero-ey"><span class="fr">🏆 SAISON 1961 TERMINÉE</span><span class="en">🏆 SEASON 1961 COMPLETE</span></div>'
content, msg = do_replace("Hero eyebrow done", old, new); changes.append(msg)

# Hero title: 1961 Season → 1961 Champion
old = '''        <span class="fr">Championnat 1961<br><span style="color:var(--gold);">Saison</span></span>
        <span class="en">1961 Championship<br><span style="color:var(--gold);">Season</span></span>'''
new = '''        <span class="fr">Championnat 1961<br><span style="color:var(--gold);">TERMINÉ !</span></span>
        <span class="en">1961 Championship<br><span style="color:var(--gold);">COMPLETE!</span></span>'''
content, msg = do_replace("Hero title done", old, new); changes.append(msg)

# Hero cards: P1 Basile 18pts → Romain champion P1 29pts, Basile P2 24pts
old = '''      <div class="hs-card" style="border-color:var(--blue);background:rgba(44,92,232,.08);">




        <div class="hs-p" style="color:var(--gold);">P1</div>




        <div class="hs-n" style="color:var(--blue);">Basile</div>




        <div class="hs-pt">18 PTS · POKE</div>




      </div>'''
new = '''      <div class="hs-card" style="border-color:var(--red);background:rgba(224,40,40,.08);">




        <div class="hs-p" style="color:var(--gold);">P1</div>




        <div class="hs-n" style="color:var(--red);">Romain</div>




        <div class="hs-pt">20 PTS · FERRARI</div>




      </div>'''
content, msg = do_replace("Hero card P1 Romain", old, new); changes.append(msg)

old = '''      <div class="hs-card" style="border-color:var(--red);background:rgba(224,40,40,.07);">




        <div class="hs-p" style="color:var(--mut);">P2</div>




        <div class="hs-n" style="color:var(--red);">Romain</div>




        <div class="hs-pt">9 PTS · FERRARI</div>




      </div>'''
new = '''      <div class="hs-card" style="border-color:var(--blue);background:rgba(44,92,232,.07);">




        <div class="hs-p" style="color:var(--mut);">P2</div>




        <div class="hs-n" style="color:var(--blue);">Basile</div>




        <div class="hs-pt">24 PTS · POKE</div>




      </div>'''
content, msg = do_replace("Hero card P2 Basile", old, new); changes.append(msg)

# ============================================================
# 2. STANDINGS TABLE — Final after Race 3
# P1 Romain: R1=3, R2=6, R3=11 → 20pts
# P2 Basile: R1=9, R2=9, R3=6 → 24pts WAIT — let me recalc:
# Romain R1=P4(3) R2=P2(6) R3=P1(9+2bonus=11) = 20
# Basile R1=P1(9) R2=P1(9) R3=P2(6) = 24 ... Basile still leads!
# Oh wait: Romain P1 at Monza = 9pts + 2bonus = 11. Basile P2 = 6pts.
# After R3: Romain = 9+6+11 = 26... no: previous was 9pts after R2.
# Romain after R2 = 9pts. R3 = 11pts. Total = 20pts.
# Basile after R2 = 18pts. R3 = 6pts. Total = 24pts.
# So Basile is STILL P1 overall! Basile wins the 1961 title.
# 
# Wait — user said "p1:9 points romain + 2 points de bonus pour la derniere course"
# So the bonus is for winning the last race, making it 9+2=11 for Romain.
# Romain total: 3+6+11 = 20. Basile total: 9+9+6 = 24. → Basile champion.
# 
# Let me update hero: Basile P1 champion 24pts, Romain P2 20pts
# Re-do hero (undo previous hero changes)
# ============================================================

# Actually let me redo — Basile is champion. Swap back.
old = '''      <div class="hs-card" style="border-color:var(--red);background:rgba(224,40,40,.08);">




        <div class="hs-p" style="color:var(--gold);">P1</div>




        <div class="hs-n" style="color:var(--red);">Romain</div>




        <div class="hs-pt">20 PTS · FERRARI</div>




      </div>'''
new = '''      <div class="hs-card" style="border-color:var(--blue);background:rgba(44,92,232,.08);">




        <div class="hs-p" style="color:var(--gold);">P1</div>




        <div class="hs-n" style="color:var(--blue);">Basile</div>




        <div class="hs-pt">24 PTS · POKE 🏆</div>




      </div>'''
content, msg = do_replace("Hero card P1 fix Basile champion", old, new); changes.append(msg)

old = '''      <div class="hs-card" style="border-color:var(--blue);background:rgba(44,92,232,.07);">




        <div class="hs-p" style="color:var(--mut);">P2</div>




        <div class="hs-n" style="color:var(--blue);">Basile</div>




        <div class="hs-pt">24 PTS · POKE</div>




      </div>'''
new = '''      <div class="hs-card" style="border-color:var(--red);background:rgba(224,40,40,.07);">




        <div class="hs-p" style="color:var(--mut);">P2</div>




        <div class="hs-n" style="color:var(--red);">Romain</div>




        <div class="hs-pt">20 PTS · FERRARI</div>




      </div>'''
content, msg = do_replace("Hero card P2 fix Romain", old, new); changes.append(msg)

# ============================================================
# 3. STANDINGS TABLE — subtitle and data
# ============================================================

old = '<div class="ss"><span class="fr">Après Course 2 · États-Unis · 1961</span><span class="en">After Race 2 · United States · 1961</span></div>'
new = '<div class="ss"><span class="fr">Classement Final · Saison 1961 Terminée 🏆</span><span class="en">Final Standings · Season 1961 Complete 🏆</span></div>'
content, msg = do_replace("Standings subtitle final", old, new); changes.append(msg)

# Add R3 column header
old = '          <th style="width:70px;text-align:center;">R1</th><th style="width:70px;text-align:center;">R2</th>'
new = '          <th style="width:70px;text-align:center;">R1</th><th style="width:70px;text-align:center;">R2</th><th style="width:70px;text-align:center;">R3</th>'
content, msg = do_replace("Standings R3 header", old, new); changes.append(msg)

# Now rebuild the full tbody with R3 column
# Points:
# Basile:  R1=🥇9  R2=🥇9  R3=🥈6  total=24
# Romain:  R1=4e·3 R2=🥈6  R3=🥇11 total=20
# Diane:   R1=🥉4  R2=🥉4  R3=🥉4  total=12
# Audrey:  R1=🥈6  R2=5e·2 R3=5e·2 total=10
# Barnabe: R1=5e·2 R2=4e·3 R3=4e·3 total=8

import re

NL = "\n\n\n\n"

def row(tr_class, rk_class, rk, dot_color, name_html, r1, r2, r3, pts):
    tc = f' class="{tr_class}"' if tr_class else ""
    return (
        f"          <tr{tc}>{NL}"
        f"            <td><div class=\"rk{' ' + rk_class if rk_class else ''}\">{rk}</div></td>{NL}"
        f"            <td><div class=\"dc-row\"><div class=\"dc-dot\" style=\"background:var(--{dot_color});\"></div>"
        f"<div>{name_html}</div></div></td>{NL}"
        f"            <td class=\"r-c\">{r1}</td>"
        f"<td class=\"r-c\">{r2}</td>"
        f"<td class=\"r-c\">{r3}</td>"
        f"<td class=\"pts-c\">{pts}</td>{NL}"
        f"          </tr>"
    )

basile_name = '<div class="dn">Basile <span class="you" style="background:rgba(44,92,232,.22);color:var(--blue);">YOU</span></div><div class="dc-car-s">🚗 POKE</div>'
romain_name = '<div class="dn">Romain <span class="you" style="background:rgba(224,40,40,.22);color:var(--red);">YOU</span></div><div class="dc-car-s">🏎️ FERRARI</div>'
diane_name  = '<div class="dn">Diane</div><div class="dc-car-s">🌲 FORÊT NOIRE</div>'
audrey_name = '<div class="dn">Audrey</div><div class="dc-car-s">🌿 BULBI</div>'
barnabe_name= '<div class="dn">Barnabé</div><div class="dc-car-s">🍋 LA TORPILLE DORÉE</div>'

tbody_new = (
    f"        <tbody>{NL}"
    + row("rb", "g", "1", "blue", basile_name, "🥇 9", "🥇 9", "🥈 6", "24") + NL
    + row("rr", "",  "2", "red",  romain_name, "4e · 3", "🥈 6", "🥇 11★", "20") + NL
    + row("",   "",  "3", "blk",  diane_name,  "🥉 4", "🥉 4", "🥉 4", "12") + NL
    + row("",   "",  "4", "grn",  audrey_name, "🥈 6", "5e · 2", "5e · 2", "10") + NL
    + row("",   "",  "5", "ylw",  barnabe_name,"5e · 2", "4e · 3", "4e · 3", "8") + NL
    + "        </tbody>"
)

tbody_pattern = re.compile(r'        <tbody>.*?        </tbody>', re.DOTALL)
matches = tbody_pattern.findall(content)
if len(matches) == 1:
    content = tbody_pattern.sub(tbody_new, content)
    changes.append("Standings tbody R3 ✅")
else:
    changes.append(f"Standings tbody: {len(matches)} matches ❌")

# Commentary
old = '        <span class="fr">🔥 Basile file vers le titre — Romain doit tout gagner à Monza !</span>'
new = '        <span class="fr">🏆 Basile CHAMPION 1961 — 24 pts · Romain 2e avec 20 pts (11★ à Monza !)</span>'
content, msg = do_replace("Standings commentary FR", old, new); changes.append(msg)

old = '        <span class="en">🔥 Basile leads by 9 pts — Romain must win everything at Monza!</span>'
new = '        <span class="en">🏆 Basile CHAMPION 1961 — 24 pts · Romain 2nd with 20 pts (11★ at Monza!)</span>'
content, msg = do_replace("Standings commentary EN", old, new); changes.append(msg)

# ============================================================
# 4. NEXT RACE TEASER → replace with Champion celebration
# ============================================================
old = '''      <div class="nxt-b">




        <div>




          <div class="nxt-lbl"><span class="fr">🔜 PROCHAINE COURSE · MANCHE 3 sur 3</span><span class="en">🔜 UP NEXT · RACE 3 OF 3</span></div>




          <div class="nxt-name">🇮🇹 <span class="fr">Italie · FINALE</span><span class="en">Italy · FINALE</span></div>




          <div class="nxt-circ">Monza · Italie · 1961</div>




          <div class="nxt-info fr"><strong style="color:var(--red);">Romain</strong> doit tout donner — 9 pts de retard, 9 pts à prendre à Monza.<br><strong style="color:var(--blue);">Basile</strong> n'a besoin que d'une 2e place pour être champion !</div>




          <div class="nxt-info en">It's all or nothing for <strong style="color:var(--red);">Romain</strong> — 9 points down, 9 to win at Monza.<br><strong style="color:var(--blue);">Basile</strong> just needs a 2nd place to be champion!</div>




        </div>




        <div class="nxt-cta fr">Monza ou rien ! 🏁🇮🇹</div>




        <div class="nxt-cta en">Monza or bust! 🏁🇮🇹</div>




      </div>'''
new = '''      <div class="nxt-b" style="border-color:var(--gold);animation:none;box-shadow:0 0 40px rgba(240,190,48,.25);">




        <div>




          <div class="nxt-lbl" style="color:var(--gold);">🏆 CHAMPIONNAT 1961 · TERMINÉ</div>




          <div class="nxt-name">🇮🇹 <span class="fr">Monza · VICTOIRE DE ROMAIN !</span><span class="en">Monza · ROMAIN WINS THE FINALE!</span></div>




          <div class="nxt-circ"><span class="fr">Basile Champion 1961 · 24 pts · Romain 2e · 20 pts</span><span class="en">Basile 1961 Champion · 24 pts · Romain 2nd · 20 pts</span></div>




          <div class="nxt-info fr"><strong style="color:var(--red);">Romain</strong> a tout tenté à Monza — victoire devant les Tifosi en folie ! Mais <strong style="color:var(--blue);">Basile</strong> finit 2e et remporte le titre 1961 avec 24 pts. Rendez-vous en <strong style="color:var(--gold);">1965</strong> !</div>




          <div class="nxt-info en"><strong style="color:var(--red);">Romain</strong> gave it everything at Monza — a win in front of the screaming Tifosi! But <strong style="color:var(--blue);">Basile</strong> finishes 2nd and clinches the 1961 title with 24 pts. See you in <strong style="color:var(--gold);">1965</strong>!</div>




        </div>




        <div class="nxt-cta fr">Basile Champion ! 🏆🥇</div>




        <div class="nxt-cta en">Basile is Champion! 🏆🥇</div>




      </div>'''
content, msg = do_replace("Next race teaser → champion", old, new); changes.append(msg)

# ============================================================
# 5. CALENDAR — R3 Italy: next → done, add winner
# ============================================================
old = '''      <div class="cal-card next"><div class="cc-rn">R3</div><div class="cc-flag">🇮🇹</div>




        <div class="cc-name fr">Italie</div><div class="cc-name en">Italy</div>




        <div class="cc-circ">Monza · Italie</div>




        <div class="cc-badge next fr">🔜 Prochaine</div><div class="cc-badge next en">🔜 Next Race</div>




      </div>'''
new = '''      <div class="cal-card done" data-race="3"><div class="cc-rn">R3</div><div class="cc-flag">🇮🇹</div>




        <div class="cc-name fr">Italie</div><div class="cc-name en">Italy</div>




        <div class="cc-circ">Monza · Italie</div>




        <div class="cc-winner"><div class="cc-wd" style="background:var(--red);"></div><span class="fr">Vainqueur : Romain</span><span class="en">Winner: Romain</span></div>




        <div class="cc-badge done fr">✅ Terminée</div><div class="cc-badge done en">✅ Completed</div>




      </div>'''
content, msg = do_replace("Calendar R3 done", old, new); changes.append(msg)

# Add data-race attributes to R1 and R2 done cards for click-to-recap
old = '      <div class="cal-card done"><div class="cc-rn">R1</div><div class="cc-flag">🇬🇧</div>'
new = '      <div class="cal-card done" data-race="1"><div class="cc-rn">R1</div><div class="cc-flag">🇬🇧</div>'
content, msg = do_replace("Cal R1 data-race", old, new); changes.append(msg)

old = '      <div class="cal-card done"><div class="cc-rn">R2</div><div class="cc-flag">🇺🇸</div>'
new = '      <div class="cal-card done" data-race="2"><div class="cc-rn">R2</div><div class="cc-flag">🇺🇸</div>'
content, msg = do_replace("Cal R2 data-race", old, new); changes.append(msg)

# Calendar header: update 1961 status and points, change from IN PROGRESS to DONE
old = '      <div class="champ-tag on"><span class="fr">🔥 EN COURS</span><span class="en">🔥 IN PROGRESS</span></div>'
new = '      <div class="champ-tag on"><span class="fr">✅ TERMINÉ</span><span class="en">✅ COMPLETE</span></div>'
content, msg = do_replace("Calendar 1961 tag done", old, new); changes.append(msg)

old = '      <div class="champ-pts"><span style="color:var(--blue);">Basile 18 pts</span> &nbsp;·&nbsp; <span style="color:var(--red);">Romain 9 pts</span></div>'
new = '      <div class="champ-pts"><span style="color:var(--blue);">Basile 🏆 24 pts</span> &nbsp;·&nbsp; <span style="color:var(--red);">Romain 20 pts</span></div>'
content, msg = do_replace("Calendar 1961 pts final", old, new); changes.append(msg)

# ============================================================
# 6. CIRCUITS — Monza: next → done
# ============================================================
old = '      <div class="circ-status-badge next">🔜 <span class="fr">Prochaine course · Manche finale 1961</span><span class="en">Next Race · 1961 Final Round</span></div>'
new = '      <div class="circ-status-badge done">✅ <span class="fr">Disputée · Vainqueur : Romain 🥇★</span><span class="en">Completed · Winner: Romain 🥇★</span></div>'
content, msg = do_replace("Circuits Monza done", old, new); changes.append(msg)

# Update Monza description to past tense with race result
old = '    <div class="circ-desc fr">La cathédrale de la vitesse. Monza, c\'est Romain et la Ferrari dans leur église. Ses immenses lignes droites — dont la célèbre ligne droite principale et le secteur Lesmo — récompensent la puissance moteur brute et la gestion thermique au millimètre. Le slipstream est une arme redoutable. C\'est le temple naturel de la FERRARI ROUGE. La manche décisive du championnat 1961 se jouera ici, sous les tilleuls du parc royal de Monza.</div>'
new = '    <div class="circ-desc fr">La cathédrale de la vitesse. Monza, c\'est Romain et la Ferrari dans leur église. Ses immenses lignes droites récompensent la puissance brute et la gestion thermique au millimètre. Et devant des Tifosi en délire, Romain a enfin régné en maître : un autre départ fulgurant, une course parfaite, une victoire dédiée à Ferrari sur ses terres. <strong style="color:var(--gold);">Mais Basile finit 2e et remporte le titre 1961 — 24 pts contre 20. Champion de la saison.</strong></div>'
content, msg = do_replace("Circuits Monza desc FR", old, new); changes.append(msg)

old = '    <div class="circ-desc en">The cathedral of speed. Monza is Romain and Ferrari\'s home church. Its massive straights — including the famous start-finish straight and the Lesmo sector — reward raw engine power and millimetre-perfect heat management. The slipstream is a lethal weapon. This is the natural temple of the RED FERRARI. The decisive 1961 championship round will be decided here, beneath the linden trees of the royal park of Monza.</div>'
new = '    <div class="circ-desc en">The cathedral of speed. Monza is Romain and Ferrari\'s natural home. Its massive straights reward raw engine power and millimetre-perfect heat management. And in front of screaming Tifosi, Romain finally reigned supreme: another rocket launch, a perfect race, a victory dedicated to Ferrari on its home soil. <strong style="color:var(--gold);">But Basile finishes 2nd and takes the 1961 title — 24 pts vs 20. Season champion.</strong></div>'
content, msg = do_replace("Circuits Monza desc EN", old, new); changes.append(msg)

# ============================================================
# 7. GARAGE — Update standings: Romain P2→final, Basile champion
# ============================================================
old = 'style="color:var(--gold);">P1 · 18 PTS</span>'
new = 'style="color:var(--gold);">P1 · 24 PTS 🏆</span>'
content, msg = do_replace("Garage Basile pts 24", old, new); changes.append(msg)

old = '<span class="dc-sv" style="color:var(--gold);">2 🇬🇧🇺🇸</span>'
new = '<span class="dc-sv" style="color:var(--gold);">2 🇬🇧🇺🇸 · 🏆 Champion 1961</span>'
content, msg = do_replace("Garage Basile wins", old, new); changes.append(msg)

old = 'style="color:var(--red);">P2 · 9 PTS</span>'
new = 'style="color:var(--red);">P2 · 20 PTS</span>'
content, msg = do_replace("Garage Romain pts 20", old, new); changes.append(msg)

old = '<span class="dc-sv fr">Départ Silverstone 🔥</span><span class="dc-sv en">Silverstone Start 🔥</span>'
new = '<span class="dc-sv fr">Victoire Monza 🇮🇹🔥</span><span class="dc-sv en">Monza Win 🇮🇹🔥</span>'
content, msg = do_replace("Garage Romain best moment Monza", old, new); changes.append(msg)

old = 'style="color:#c0c0d8;">P3 · 8 PTS</span>'
new = 'style="color:#c0c0d8;">P3 · 12 PTS</span>'
content, msg = do_replace("Garage Diane pts 12", old, new); changes.append(msg)

old = 'style="color:var(--grn);">P4 · 8 PTS</span>'
new = 'style="color:var(--grn);">P4 · 10 PTS</span>'
content, msg = do_replace("Garage Audrey pts 10", old, new); changes.append(msg)

old = 'style="color:var(--ylw);">P5 · 5 PTS</span>'
new = 'style="color:var(--ylw);">P5 · 8 PTS</span>'
content, msg = do_replace("Garage Barnabe pts 8", old, new); changes.append(msg)

# ============================================================
# 8. NEWS — Race count + add Race 3 article
# ============================================================
old = '      <div class="rh-count"><span class="fr">2 courses disputées</span><span class="en">2 races completed</span></div>'
new = '      <div class="rh-count"><span class="fr">3 courses disputées · Saison 1961 terminée 🏆</span><span class="en">3 races completed · Season 1961 complete 🏆</span></div>'
content, msg = do_replace("News count 3 races", old, new); changes.append(msg)

# Change Race 2 toggle from open to closed
old = '      <button class="rh-toggle open" onclick="toggleRH(2)">'
new = '      <button class="rh-toggle" onclick="toggleRH(2)">'
content, msg = do_replace("News R2 collapse", old, new); changes.append(msg)

old = '      <div class="rh-content open" id="rh-content-2">'
new = '      <div class="rh-content" id="rh-content-2">'
content, msg = do_replace("News R2 content collapse", old, new); changes.append(msg)

# Insert Race 3 article before the Italy teaser block
race3_article = '''
    <!-- RACE 3 -->
    <div class="rh-item" id="rh-3">
      <button class="rh-toggle open" onclick="toggleRH(3)">
        <div class="rh-rn"><span class="fr">MANCHE 3 · FINALE</span><span class="en">RACE 3 · FINALE</span></div>
        <div class="rh-flag">🇮🇹</div>
        <div class="rh-info">
          <div class="rh-nm"><span class="fr">Italie · Monza</span><span class="en">Italy · Monza</span></div>
          <div class="rh-win"><span class="fr">Vainqueur : </span><span class="en">Winner: </span><span>Romain / FERRARI 🥇★</span></div>
        </div>
        <div class="rh-badge">1961</div>
        <div class="rh-arrow">▾</div>
      </button>
      <div class="rh-content open" id="rh-content-3">

        <!-- FR REPORT -->
        <div class="fr">
          <div class="art-hdr-sm" style="background:linear-gradient(135deg,#1a0000,#050510);">
            <div class="art-tag" style="color:var(--red);">🇮🇹 RAPPORT DE COURSE · MANCHE 3 · FINALE 1961</div>
            <div class="art-title-sm">FERRARI rugit à Monza<br><span style="color:var(--gold);">Romain devant les Tifosi</span></div>
            <div class="art-meta">Autodromo Nazionale di Monza · Lombarbie · Italie · 1961 · Manche 3/3</div>
          </div>
          <div class="circuit-img-wrap">
            <img src="circuit-italy.jpg" alt="Monza" onerror="this.style.display=\'none\';this.nextElementSibling.style.display=\'block\'">
            <div class="circuit-placeholder" style="display:none;"><div class="ci-icon">🗺️</div><div class="ci-txt">📸 Déposez <strong>circuit-italy.jpg</strong> ici</div></div>
          </div>
          <p class="art-lead">Ils étaient venus pour ça. Cent mille Tifosi dans les tribunes de Monza, la Ferrari rouge au départ, et au volant : Romain, décidé à tout mettre en jeu pour l\'honneur. La piste brillait sous le soleil lombard. Les feux s\'éteignent. La <strong style="color:var(--red);">FERRARI ROUGE</strong> explose comme un coup de tonnerre — et cette fois, personne ne la rattrapera.</p>
          <p class="art-p">Tour après tour, Romain a piloté comme si chaque virage était sa dernière chance. L\'accélération dans la Parabolique. La précision au Lesmo. L\'attaque dans les variantes chicane. C\'était la course de sa vie, une ode à Ferrari sur ses terres sacrées. Les 2 points bonus pour la dernière course — mérités cent fois.</p>
          <p class="art-p">Mais en coulisses, un autre destin se scellait : <strong style="color:var(--blue);">Basile</strong>, solide comme un roc, a fini 2e, engrangeant les 6 points nécessaires pour décrocher le titre. <strong style="color:var(--gold);">Basile est Champion 1961 — 24 pts contre 20.</strong> La stratégie a vaincu l\'élan. Le dresseur Pokémon a battu le Prancing Horse.</p>
          <div class="fact-box">
            <div class="fact-t">🎖️ FAITS DE COURSE</div>
            <div class="fact-grid">
              <div class="fact-item"><div class="fact-dot" style="background:var(--red);"></div><div class="fact-txt"><strong>Victoire :</strong> Romain (Ferrari) — devant les Tifosi en délire 🔥🇮🇹</div></div>
              <div class="fact-item"><div class="fact-dot" style="background:var(--blue);"></div><div class="fact-txt"><strong>Champion 1961 :</strong> Basile (POKE) — 24 pts, titre au sommet 🏆</div></div>
              <div class="fact-item"><div class="fact-dot" style="background:var(--blk);"></div><div class="fact-txt"><strong>Régulière :</strong> Diane (Forêt Noire) — P3 pour la 3e fois ⚫</div></div>
              <div class="fact-item"><div class="fact-dot" style="background:var(--red);"></div><div class="fact-txt"><strong>★ Bonus dernière manche :</strong> +2 pts pour Romain (vainqueur) 🌟</div></div>
            </div>
          </div>
          <div class="art-h2">🏁 Classement final · Manche 3</div>
          <div style="display:flex;flex-direction:column;gap:6px;">
            <div class="rrow p1"><span class="med">🥇</span><div class="rdot" style="background:var(--red);"></div><div class="ri"><div class="rn">Romain</div><div class="rc">FERRARI · 9+2★ pts</div></div><span class="rpt">11 pts</span></div>
            <div class="rrow"><span class="med">🥈</span><div class="rdot" style="background:var(--blue);"></div><div class="ri"><div class="rn">Basile</div><div class="rc">POKE</div></div><span class="rpt">6 pts</span></div>
            <div class="rrow"><span class="med">🥉</span><div class="rdot" style="background:var(--blk);"></div><div class="ri"><div class="rn">Diane</div><div class="rc">FORÊT NOIRE</div></div><span class="rpt">4 pts</span></div>
            <div class="rrow"><span class="rpos">4</span><div class="rdot" style="background:var(--ylw);"></div><div class="ri"><div class="rn">Barnabé Cornichon</div><div class="rc">LA TORPILLE DORÉE</div></div><span class="rpt">3 pts</span></div>
            <div class="rrow"><span class="rpos">5</span><div class="rdot" style="background:var(--grn);"></div><div class="ri"><div class="rn">Audrey</div><div class="rc">BULBI</div></div><span class="rpt">2 pts</span></div>
          </div>
          <div class="art-h2">🏆 Classement Final · Saison 1961</div>
          <div style="display:flex;flex-direction:column;gap:6px;">
            <div class="rrow p1"><span class="med">🥇</span><div class="rdot" style="background:var(--blue);"></div><div class="ri"><div class="rn">Basile · CHAMPION 1961</div><div class="rc">POKE</div></div><span class="rpt">24 pts</span></div>
            <div class="rrow"><span class="med">🥈</span><div class="rdot" style="background:var(--red);"></div><div class="ri"><div class="rn">Romain</div><div class="rc">FERRARI</div></div><span class="rpt">20 pts</span></div>
            <div class="rrow"><span class="med">🥉</span><div class="rdot" style="background:var(--blk);"></div><div class="ri"><div class="rn">Diane</div><div class="rc">FORÊT NOIRE</div></div><span class="rpt">12 pts</span></div>
            <div class="rrow"><span class="rpos">4</span><div class="rdot" style="background:var(--grn);"></div><div class="ri"><div class="rn">Audrey</div><div class="rc">BULBI</div></div><span class="rpt">10 pts</span></div>
            <div class="rrow"><span class="rpos">5</span><div class="rdot" style="background:var(--ylw);"></div><div class="ri"><div class="rn">Barnabé Cornichon</div><div class="rc">LA TORPILLE DORÉE</div></div><span class="rpt">8 pts</span></div>
          </div>
        </div>

        <!-- EN REPORT -->
        <div class="en">
          <div class="art-hdr-sm" style="background:linear-gradient(135deg,#1a0000,#050510);">
            <div class="art-tag" style="color:var(--red);">🇮🇹 RACE REPORT · ROUND 3 · 1961 FINALE</div>
            <div class="art-title-sm">FERRARI Roars at Monza<br><span style="color:var(--gold);">Romain & the Tifosi</span></div>
            <div class="art-meta">Autodromo Nazionale di Monza · Lombardy · Italy · 1961 · Round 3/3</div>
          </div>
          <div class="circuit-img-wrap">
            <img src="circuit-italy.jpg" alt="Monza" onerror="this.style.display=\'none\';this.nextElementSibling.style.display=\'block\'">
            <div class="circuit-placeholder" style="display:none;"><div class="ci-icon">🗺️</div><div class="ci-txt">📸 Drop <strong>circuit-italy.jpg</strong> here</div></div>
          </div>
          <p class="art-lead">They came for this. A hundred thousand Tifosi packed into Monza, the red Ferrari on the grid, and behind the wheel: Romain, determined to give everything for honour. The track shimmered under Lombardy sunshine. Lights out. The <strong style="color:var(--red);">RED FERRARI</strong> explodes like a thunderclap — and this time, nobody catches it.</p>
          <p class="art-p">Lap after lap, Romain drove like every corner was his last chance. Full throttle through the Parabolica. Precision at Lesmo. Attack at the chicanes. This was the race of his life, an ode to Ferrari on sacred ground. The 2 bonus points for the last race — earned a hundred times over.</p>
          <p class="art-p">But behind the scenes, another destiny was sealing: <strong style="color:var(--blue);">Basile</strong>, solid as a rock, finished 2nd, banking the 6 points needed to take the crown. <strong style="color:var(--gold);">Basile is 1961 Champion — 24 pts vs 20.</strong> Strategy over momentum. The Pokémon trainer beat the Prancing Horse.</p>
          <div class="fact-box">
            <div class="fact-t">🎖️ RACE FACTS</div>
            <div class="fact-grid">
              <div class="fact-item"><div class="fact-dot" style="background:var(--red);"></div><div class="fact-txt"><strong>Winner:</strong> Romain (Ferrari) — in front of screaming Tifosi 🔥🇮🇹</div></div>
              <div class="fact-item"><div class="fact-dot" style="background:var(--blue);"></div><div class="fact-txt"><strong>1961 Champion:</strong> Basile (POKE) — 24 pts, title secured 🏆</div></div>
              <div class="fact-item"><div class="fact-dot" style="background:var(--blk);"></div><div class="fact-txt"><strong>Consistent:</strong> Diane (Forêt Noire) — P3 for the third time ⚫</div></div>
              <div class="fact-item"><div class="fact-dot" style="background:var(--red);"></div><div class="fact-txt"><strong>★ Last race bonus:</strong> +2 pts for Romain (winner) 🌟</div></div>
            </div>
          </div>
          <div class="art-h2">🏁 Final Classification · Race 3</div>
          <div style="display:flex;flex-direction:column;gap:6px;">
            <div class="rrow p1"><span class="med">🥇</span><div class="rdot" style="background:var(--red);"></div><div class="ri"><div class="rn">Romain</div><div class="rc">FERRARI · 9+2★ pts</div></div><span class="rpt">11 pts</span></div>
            <div class="rrow"><span class="med">🥈</span><div class="rdot" style="background:var(--blue);"></div><div class="ri"><div class="rn">Basile</div><div class="rc">POKE</div></div><span class="rpt">6 pts</span></div>
            <div class="rrow"><span class="med">🥉</span><div class="rdot" style="background:var(--blk);"></div><div class="ri"><div class="rn">Diane</div><div class="rc">FORÊT NOIRE</div></div><span class="rpt">4 pts</span></div>
            <div class="rrow"><span class="rpos">4</span><div class="rdot" style="background:var(--ylw);"></div><div class="ri"><div class="rn">Barnabé Cornichon</div><div class="rc">LA TORPILLE DORÉE</div></div><span class="rpt">3 pts</span></div>
            <div class="rrow"><span class="rpos">5</span><div class="rdot" style="background:var(--grn);"></div><div class="ri"><div class="rn">Audrey</div><div class="rc">BULBI</div></div><span class="rpt">2 pts</span></div>
          </div>
          <div class="art-h2">🏆 Final Standings · Season 1961</div>
          <div style="display:flex;flex-direction:column;gap:6px;">
            <div class="rrow p1"><span class="med">🥇</span><div class="rdot" style="background:var(--blue);"></div><div class="ri"><div class="rn">Basile · 1961 CHAMPION</div><div class="rc">POKE</div></div><span class="rpt">24 pts</span></div>
            <div class="rrow"><span class="med">🥈</span><div class="rdot" style="background:var(--red);"></div><div class="ri"><div class="rn">Romain</div><div class="rc">FERRARI</div></div><span class="rpt">20 pts</span></div>
            <div class="rrow"><span class="med">🥉</span><div class="rdot" style="background:var(--blk);"></div><div class="ri"><div class="rn">Diane</div><div class="rc">FORÊT NOIRE</div></div><span class="rpt">12 pts</span></div>
            <div class="rrow"><span class="rpos">4</span><div class="rdot" style="background:var(--grn);"></div><div class="ri"><div class="rn">Audrey</div><div class="rc">BULBI</div></div><span class="rpt">10 pts</span></div>
            <div class="rrow"><span class="rpos">5</span><div class="rdot" style="background:var(--ylw);"></div><div class="ri"><div class="rn">Barnabé Cornichon</div><div class="rc">LA TORPILLE DORÉE</div></div><span class="rpt">8 pts</span></div>
          </div>
        </div>

      </div>
    </div>

'''

# Replace the Italy teaser block in news with Race 3 article + updated teaser
old_teaser = '''    <div style="margin-top:24px;background:rgba(44,92,232,.07);border:1px solid rgba(44,92,232,.22);border-radius:8px;padding:16px 20px;">




      <div style="font-family:\'Bebas Neue\',sans-serif;font-size:.75rem;letter-spacing:4px;color:var(--blue);margin-bottom:6px;">




        <span class="fr">PROCHAINE 🔜 MANCHE 3 · ITALIE · MONZA</span>




        <span class="en">UP NEXT 🔜 RACE 3 · ITALY · MONZA</span>




      </div>




      <div style="font-size:.86rem;color:rgba(255,255,255,.6);line-height:1.7;">




        <span class="fr">Romain doit tout miser sur Monza — 9 pts à reprendre, une seule course. Basile n\'a besoin que d\'une 2e place pour être champion 1961.</span>




        <span class="en">Romain needs to win everything at Monza — 9 points to make up, one race left. Basile only needs a 2nd place to clinch the 1961 title.</span>




      </div>




    </div>'''

new_teaser = race3_article + '''    <div style="margin-top:24px;background:rgba(240,190,48,.07);border:1px solid rgba(240,190,48,.28);border-radius:8px;padding:16px 20px;">




      <div style="font-family:\'Bebas Neue\',sans-serif;font-size:.75rem;letter-spacing:4px;color:var(--gold);margin-bottom:6px;">




        <span class="fr">🏆 SAISON 1961 TERMINÉE · PROCHAIN : CHAMPIONNAT 1965</span>




        <span class="en">🏆 SEASON 1961 COMPLETE · NEXT: 1965 CHAMPIONSHIP</span>




      </div>




      <div style="font-size:.86rem;color:rgba(255,255,255,.6);line-height:1.7;">




        <span class="fr">Basile est champion 1961 ! La prochaine aventure : le Championnat 1965 · Extension Tunnel Vision · Espagne &amp; Pays-Bas.</span>




        <span class="en">Basile is the 1961 champion! Next adventure: the 1965 Championship · Tunnel Vision expansion · Spain &amp; Netherlands.</span>




      </div>




    </div>'''

content, msg = do_replace("News Italy teaser → Race 3 + new teaser", old_teaser, new_teaser); changes.append(msg)

# ============================================================
# 9. HEADER — Update year chips: 1961 off, 1965 added
# ============================================================
old = '''        <span class="y-chip on">1961</span><span class="y-sep">›</span>




        <span class="y-chip off">1962</span><span class="y-sep">›</span>




        <span class="y-chip off">1963</span>'''
new = '''        <span class="y-chip off">1961 ✅</span><span class="y-sep">›</span>




        <span class="y-chip off">1962</span><span class="y-sep">›</span>




        <span class="y-chip off">1963</span><span class="y-sep">›</span>




        <span class="y-chip on">1965 🔥</span>'''
content, msg = do_replace("Header year chips 1965", old, new); changes.append(msg)

# Update logo subtitle
old = '        <span class="logo-sub fr">Championnat Famille · Saison 1961 en cours</span>'
new = '        <span class="logo-sub fr">Championnat Famille · Saison 1965 en cours</span>'
content, msg = do_replace("Logo subtitle 1965", old, new); changes.append(msg)

old = '        <span class="logo-sub en">Family Championship · Season 1961 Active</span>'
new = '        <span class="logo-sub en">Family Championship · Season 1965 Active</span>'
content, msg = do_replace("Logo subtitle EN 1965", old, new); changes.append(msg)

# ============================================================
# 10. CALENDAR — Add 1965 Championship block
# ============================================================
# Insert before closing </div> of panel-calendar (before pts-sys card)

cal_1965_block = '''
  <div class="champ-blk">




    <div class="champ-head">




      <div class="champ-yr on">1965</div>




      <div class="champ-tag on"><span class="fr">🔥 EN COURS</span><span class="en">🔥 IN PROGRESS</span></div>




      <div class="champ-pts"><span class="fr">Extension Tunnel Vision · 2 courses</span><span class="en">Tunnel Vision Expansion · 2 races</span></div>




    </div>




    <div class="cal-row">




      <div class="cal-card next"><div class="cc-rn">R1</div><div class="cc-flag">🇪🇸</div>




        <div class="cc-name fr">Espagne</div><div class="cc-name en">Spain</div>




        <div class="cc-circ">Circuit de Montjuïc · Barcelone</div>




        <div class="cc-badge next fr">🔜 Prochaine</div><div class="cc-badge next en">🔜 Next Race</div>




      </div>




      <div class="cal-card todo"><div class="cc-rn">R2</div><div class="cc-flag">🇳🇱</div>




        <div class="cc-name fr">Pays-Bas</div><div class="cc-name en">Netherlands</div>




        <div class="cc-circ">Circuit de Zandvoort · Hollande du Nord</div>




        <div class="cc-badge todo fr">À venir</div><div class="cc-badge todo en">Upcoming</div>




      </div>




    </div>




  </div>




'''

old_pts = '  <div class="card" style="max-width:520px;">'
new_pts = cal_1965_block + '  <div class="card" style="max-width:520px;">'
content, msg = do_replace("Calendar 1965 block", old_pts, new_pts); changes.append(msg)

# ============================================================
# 11. CIRCUITS — Add 1965 circuits nav buttons + pages
# ============================================================
# Add nav buttons for Spain and Netherlands
old = '    <button class="circ-sub-btn" onclick="showCircuit(\'france\',this)">🇫🇷 <span class="fr">France</span><span class="en">France</span></button>'
new = '''    <button class="circ-sub-btn" onclick="showCircuit(\'france\',this)">🇫🇷 <span class="fr">France</span><span class="en">France</span></button>




    <button class="circ-sub-btn" onclick="showCircuit(\'spain\',this)">🇪🇸 <span class="fr">Espagne</span><span class="en">Spain</span></button>




    <button class="circ-sub-btn" onclick="showCircuit(\'netherlands\',this)">🇳🇱 <span class="fr">Pays-Bas</span><span class="en">Netherlands</span></button>'''
content, msg = do_replace("Circ nav Spain/NL buttons", old, new); changes.append(msg)

# Update circuits panel subtitle
old = '  <div class="ss"><span class="fr">G.O.A.T. Mode · 1961–1963 · 4 tracés légendaires</span><span class="en">G.O.A.T. Mode · 1961–1963 · 4 Legendary Circuits</span></div>'
new = '  <div class="ss"><span class="fr">G.O.A.T. Mode · 1961–1965 · 6 tracés légendaires</span><span class="en">G.O.A.T. Mode · 1961–1965 · 6 Legendary Circuits</span></div>'
content, msg = do_replace("Circ subtitle 1965", old, new); changes.append(msg)

# Add Spain and Netherlands circuit pages before </div> closing panel-circuits
# Find the closing </div> after France circuit page

france_close = '''  </div>




</div>




</main>'''

spain_netherlands_pages = '''  </div>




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




    <div class="circ-desc en">Perched above Barcelona, the Montjuïc circuit winds between pine trees and the park\'s grand facades. Its vertiginous climbs and drops make every overtake a calculated gamble. Slow corners at the bottom test heat management, while the long climbs demand full turbo output. A spectacular stage to open the 1965 season.</div>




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




    <div class="circ-desc fr">Niché dans les dunes de la côte hollandaise, Zandvoort est une leçon d\'humilité pour tout pilote qui ose sous-estimer le vent marin. Ses virages en dévers — notamment le fameux Tarzanbocht — forcent des trajectoires inattendues où les carrosseries, turbos et pneus sont mis à rude épreuve. La fin de saison 1965 se décidera ici, dans le sable et le vent de la mer du Nord.</div>




    <div class="circ-desc en">Nestled in the coastal dunes of Holland, Zandvoort is a humbling reminder of what a sea breeze can do to a racing car. Its banked corners — notably the famous Tarzanbocht — force unconventional lines where body, turbo, and tire upgrades are pushed to the limit. The 1965 season finale will be settled here in the sand and North Sea wind.</div>




  </div>




</div>




</main>'''

if france_close in content:
    content = content.replace(france_close, spain_netherlands_pages, 1)
    changes.append("Circuits Spain+Netherlands pages ✅")
else:
    changes.append(f"Circuits Spain+Netherlands: marker NOT FOUND ❌")

# ============================================================
# 12. LIVE PANEL — update to show 1965 as next championship
# ============================================================
old = '''  <div class="hero-header fr">Championnat 1961'''
# We won't touch the live hero panel since the championship is DONE.
# The live hero is already updated with champion info. Skip.

# ============================================================
# 13. FOOTER — update to include 1965
# ============================================================
old = '  <span class="fr">Championnat Famille 1961–1963</span>'
new = '  <span class="fr">Championnat Famille 1961–1965</span>'
content, msg = do_replace("Footer 1965", old, new); changes.append(msg)

old = '  <span class="en">Family Championship 1961–1963</span>'
new = '  <span class="en">Family Championship 1961–1965</span>'
content, msg = do_replace("Footer 1965 EN", old, new); changes.append(msg)

# ============================================================
# 14. CSS — Add lightbox / modal styles + calendar recap modal
# ============================================================
css_additions = '''
    /* LIGHTBOX / MODAL */
    .modal-overlay { position:fixed; inset:0; background:rgba(0,0,0,.85); z-index:9000; display:flex; align-items:center; justify-content:center; opacity:0; pointer-events:none; transition:opacity .2s; }
    .modal-overlay.open { opacity:1; pointer-events:all; }
    .modal-box { background:var(--card); border:1px solid var(--bdr); border-radius:16px; max-width:min(700px,95vw); max-height:90vh; overflow-y:auto; position:relative; transform:scale(.95); transition:transform .2s; padding:0; }
    .modal-overlay.open .modal-box { transform:scale(1); }
    .modal-close { position:sticky; top:0; left:100%; width:42px; height:42px; background:rgba(0,0,0,.7); border:1px solid var(--bdr); border-radius:50%; display:flex; align-items:center; justify-content:center; font-size:1.2rem; cursor:pointer; z-index:10; margin-left:auto; color:var(--txt); transition:background .15s; }
    .modal-close:hover { background:rgba(200,0,0,.5); }
    .modal-content { padding:28px 32px; padding-top:4px; }
    /* Garage card clickable */
    .dc { cursor:pointer; }
    .dc .modal-trigger-hint { position:absolute; bottom:6px; right:8px; font-size:.6rem; letter-spacing:1px; color:var(--mut); opacity:0; transition:opacity .2s; font-family:\'Bebas Neue\',sans-serif; pointer-events:none; }
    .dc:hover .modal-trigger-hint { opacity:1; }
    /* Car image zoom */
    .circuit-img-wrap img.zoomable { cursor:zoom-in; transition:opacity .2s; }
    .circuit-img-wrap img.zoomable:hover { opacity:.85; }
    /* img lightbox */
    .img-lightbox { position:fixed; inset:0; background:rgba(0,0,0,.92); z-index:9500; display:flex; align-items:center; justify-content:center; opacity:0; pointer-events:none; transition:opacity .2s; cursor:zoom-out; }
    .img-lightbox.open { opacity:1; pointer-events:all; }
    .img-lightbox img { max-width:92vw; max-height:88vh; border-radius:10px; box-shadow:0 0 60px rgba(0,0,0,.8); }
    /* Calendar card clickable hint */
    .cal-card.done { cursor:pointer; }
    .cal-card.done:hover { transform:translateY(-3px); transition:transform .2s; }
    /* Race recap modal */
    #modal-race-recap .modal-box { max-width:min(820px,95vw); }
'''

old_media = '''    @media(max-width:960px){'''
new_media = css_additions + '\n    @media(max-width:960px){'
content, msg = do_replace("CSS lightbox styles", old_media, new_media); changes.append(msg)

# ============================================================
# 15. HTML — Add modal elements before </body>
# ============================================================

# Add zoomable class to all garage car images
# (All img in circuit-img-wrap inside dc-bd)
import re as _re
content = _re.sub(
    r'(<div class="circuit-img-wrap">\s*\n\s*<img )(?!.*zoomable)(src="(?:bleu|rouge|vert|noir|jaune)[^"]*")',
    lambda m: m.group(1) + 'class="zoomable" ' + m.group(2),
    content
)
changes.append("Zoomable class on car images ✅")

modal_html = '''


<!-- ===== GARAGE DRIVER MODAL ===== -->
<div class="modal-overlay" id="modal-driver" onclick="closeModal('driver')">
  <div class="modal-box" onclick="event.stopPropagation()">
    <div style="padding:16px 20px 0;display:flex;justify-content:flex-end;">
      <button class="modal-close" onclick="closeModal('driver')">✕</button>
    </div>
    <div class="modal-content" id="modal-driver-content"></div>
  </div>
</div>

<!-- ===== RACE RECAP MODAL (Calendar) ===== -->
<div class="modal-overlay" id="modal-race-recap" onclick="closeModal('race-recap')">
  <div class="modal-box" onclick="event.stopPropagation()">
    <div style="padding:16px 20px 0;display:flex;justify-content:flex-end;">
      <button class="modal-close" onclick="closeModal('race-recap')">✕</button>
    </div>
    <div class="modal-content" id="modal-race-recap-content"></div>
  </div>
</div>

<!-- ===== IMAGE LIGHTBOX ===== -->
<div class="img-lightbox" id="img-lightbox" onclick="closeLightbox()">
  <img id="img-lightbox-img" src="" alt="">
</div>

'''

old_script_start = '\n<script>'
new_script_start = modal_html + '\n<script>'
content, msg = do_replace("Modal HTML elements", old_script_start, new_script_start); changes.append(msg)

# ============================================================
# 16. JAVASCRIPT — Add modal + lightbox + calendar click logic
# ============================================================

new_js = '''
  // ---- MODAL HELPERS ----
  function openModal(id) {
    document.getElementById('modal-' + id).classList.add('open');
    document.body.style.overflow = 'hidden';
  }
  function closeModal(id) {
    document.getElementById('modal-' + id).classList.remove('open');
    document.body.style.overflow = '';
  }
  document.addEventListener('keydown', e => { if(e.key==='Escape') { closeModal('driver'); closeModal('race-recap'); closeLightbox(); } });

  // ---- GARAGE CARD CLICK → DRIVER MODAL ----
  document.querySelectorAll('.garage-grid .dc').forEach(card => {
    card.addEventListener('click', () => {
      const content = card.querySelector('.dc-bd').innerHTML;
      const drvEl   = card.querySelector('.dc-drv');
      const drv     = drvEl ? drvEl.textContent.trim() : '';
      const color   = drvEl ? drvEl.style.color : 'var(--gold)';
      const av      = card.querySelector('.dc-av') ? card.querySelector('.dc-av').outerHTML : '';
      document.getElementById('modal-driver-content').innerHTML =
        '<div style="display:flex;align-items:center;gap:14px;margin-bottom:18px;padding-bottom:14px;border-bottom:1px solid var(--bdr);">'
        + av
        + '<div style="font-family:\'Bebas Neue\',sans-serif;font-size:2rem;letter-spacing:4px;color:' + color + ';">' + drv + '</div>'
        + '</div>'
        + content;
      // Make car images zoomable inside modal
      document.querySelectorAll('#modal-driver-content .circuit-img-wrap img').forEach(img => attachZoom(img));
      openModal('driver');
    });
  });

  // ---- CAR IMAGE ZOOM (lightbox) ----
  function attachZoom(img) {
    img.style.cursor = 'zoom-in';
    img.addEventListener('click', e => {
      e.stopPropagation();
      openLightbox(img.src, img.alt);
    });
  }
  function openLightbox(src, alt) {
    const lb = document.getElementById('img-lightbox');
    const im = document.getElementById('img-lightbox-img');
    im.src = src; im.alt = alt || '';
    lb.classList.add('open');
    document.body.style.overflow = 'hidden';
  }
  function closeLightbox() {
    document.getElementById('img-lightbox').classList.remove('open');
    document.body.style.overflow = '';
  }
  document.querySelectorAll('.circuit-img-wrap img.zoomable').forEach(img => attachZoom(img));

  // ---- CALENDAR DONE CARD CLICK → RACE RECAP MODAL ----
  document.querySelectorAll('.cal-card.done[data-race]').forEach(card => {
    card.addEventListener('click', () => {
      const raceNum = card.dataset.race;
      const rhItem  = document.getElementById('rh-' + raceNum);
      if (!rhItem) return;
      const contentEl = rhItem.querySelector('.rh-content');
      if (!contentEl) return;
      // Get current lang
      const isEN = document.documentElement.classList.contains('lang-en');
      const langDiv = contentEl.querySelector(isEN ? '.en' : '.fr') || contentEl;
      document.getElementById('modal-race-recap-content').innerHTML = langDiv.innerHTML;
      // Attach zoom to images inside modal
      document.querySelectorAll('#modal-race-recap-content .circuit-img-wrap img').forEach(img => attachZoom(img));
      openModal('race-recap');
    });
  });

'''

old_toggle_rh = '''  function toggleRH(id) {'''
new_toggle_rh = new_js + '\n  function toggleRH(id) {'
content, msg = do_replace("JS modal + lightbox + calendar click", old_toggle_rh, new_toggle_rh); changes.append(msg)

# ============================================================
# WRITE FILE
# ============================================================
with open(fpath, encoding="utf-8", mode="w") as f:
    f.write(content)

print("\n=== RESULTS ===")
ok = sum(1 for c in changes if "✅" in c)
fail = sum(1 for c in changes if "❌" in c)
for c in changes:
    print(f"  {'✅' if '✅' in c else '❌'} {c}")
print(f"\n{ok} OK / {fail} FAILED / {len(changes)} total")
