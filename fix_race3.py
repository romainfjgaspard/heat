#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Fix remaining 10 failures from update_race3_and_features.py"""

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
# 1. Hero title: Saison → TERMINÉ!
# ============================================================
old = '''      <div class="hero-title">




        <span class="fr">Championnat 1961<br><span style="color:var(--gold);">Saison</span></span>




        <span class="en">1961 Championship<br><span style="color:var(--gold);">Season</span></span>




      </div>'''
new = '''      <div class="hero-title">




        <span class="fr">Championnat 1961<br><span style="color:var(--gold);">TERMINÉ !</span></span>




        <span class="en">1961 Championship<br><span style="color:var(--gold);">COMPLETE!</span></span>




      </div>'''
content, msg = do_replace("Hero title done", old, new); changes.append(msg)

# ============================================================
# 2. Hero cards: update points (still show old 18 / 9 pts)
# ============================================================
old = '''      <div class="hs-card" style="border-color:var(--blue);background:rgba(44,92,232,.08);">




        <div class="hs-p" style="color:var(--gold);">P1</div>




        <div class="hs-n" style="color:var(--blue);">Basile</div>




        <div class="hs-pt">18 PTS · POKE</div>




      </div>'''
new = '''      <div class="hs-card" style="border-color:var(--blue);background:rgba(44,92,232,.08);">




        <div class="hs-p" style="color:var(--gold);">P1</div>




        <div class="hs-n" style="color:var(--blue);">Basile</div>




        <div class="hs-pt">24 PTS · POKE 🏆</div>




      </div>'''
content, msg = do_replace("Hero Basile 24pts", old, new); changes.append(msg)

old = '''      <div class="hs-card" style="border-color:var(--red);background:rgba(224,40,40,.07);">




        <div class="hs-p" style="color:var(--mut);">P2</div>




        <div class="hs-n" style="color:var(--red);">Romain</div>




        <div class="hs-pt">9 PTS · FERRARI</div>




      </div>'''
new = '''      <div class="hs-card" style="border-color:var(--red);background:rgba(224,40,40,.07);">




        <div class="hs-p" style="color:var(--mut);">P2</div>




        <div class="hs-n" style="color:var(--red);">Romain</div>




        <div class="hs-pt">20 PTS · FERRARI</div>




      </div>'''
content, msg = do_replace("Hero Romain 20pts", old, new); changes.append(msg)

# ============================================================
# 3. Next-race teaser → champion celebration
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
content, msg = do_replace("nxt-b champion", old, new); changes.append(msg)

# ============================================================
# 4. Calendar R3 Italy: next → done with winner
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
content, msg = do_replace("Cal R3 done", old, new); changes.append(msg)

# ============================================================
# 5. News: Italy teaser → Race 3 article + 1965 teaser
# ============================================================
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
            <div class="art-meta">Autodromo Nazionale di Monza · Lombardie · Italie · 1961 · Manche 3/3</div>
          </div>
          <div class="circuit-img-wrap">
            <img src="circuit-italy.jpg" alt="Monza" onerror="this.style.display='none';this.nextElementSibling.style.display='block'">
            <div class="circuit-placeholder" style="display:none;"><div class="ci-icon">🗺️</div><div class="ci-txt">📸 Déposez <strong>circuit-italy.jpg</strong> ici</div></div>
          </div>
          <p class="art-lead">Ils étaient venus pour ça. Cent mille Tifosi dans les tribunes de Monza, la Ferrari rouge au départ, et au volant : Romain, décidé à tout mettre en jeu pour l'honneur. La piste brillait sous le soleil lombard. Les feux s'éteignent. La <strong style="color:var(--red);">FERRARI ROUGE</strong> explose comme un coup de tonnerre — et cette fois, personne ne la rattrapera.</p>
          <p class="art-p">Tour après tour, Romain a piloté comme si chaque virage était sa dernière chance. L'accélération dans la Parabolique. La précision au Lesmo. L'attaque dans les variantes chicane. C'était la course de sa vie, une ode à Ferrari sur ses terres sacrées. Les 2 points bonus pour la dernière course — mérités cent fois.</p>
          <p class="art-p">Mais en coulisses, un autre destin se scellait : <strong style="color:var(--blue);">Basile</strong>, solide comme un roc, a fini 2e, engrangeant les 6 points nécessaires pour décrocher le titre. <strong style="color:var(--gold);">Basile est Champion 1961 — 24 pts contre 20.</strong> La stratégie a vaincu l'élan. Le dresseur Pokémon a battu le Prancing Horse.</p>
          <div class="fact-box">
            <div class="fact-t">🎖️ FAITS DE COURSE</div>
            <div class="fact-grid">
              <div class="fact-item"><div class="fact-dot" style="background:var(--red);"></div><div class="fact-txt"><strong>Victoire :</strong> Romain (Ferrari) — devant les Tifosi en délire 🔥🇮🇹</div></div>
              <div class="fact-item"><div class="fact-dot" style="background:var(--blue);"></div><div class="fact-txt"><strong>Champion 1961 :</strong> Basile (POKE) — 24 pts, titre en poche 🏆</div></div>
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
            <div class="art-title-sm">FERRARI Roars at Monza<br><span style="color:var(--gold);">Romain &amp; the Tifosi</span></div>
            <div class="art-meta">Autodromo Nazionale di Monza · Lombardy · Italy · 1961 · Round 3/3</div>
          </div>
          <div class="circuit-img-wrap">
            <img src="circuit-italy.jpg" alt="Monza" onerror="this.style.display='none';this.nextElementSibling.style.display='block'">
            <div class="circuit-placeholder" style="display:none;"><div class="ci-icon">🗺️</div><div class="ci-txt">📸 Drop <strong>circuit-italy.jpg</strong> here</div></div>
          </div>
          <p class="art-lead">They came for this. A hundred thousand Tifosi packed into Monza, the red Ferrari on the grid, and behind the wheel: Romain, determined to give everything for honour. The track shimmered under Lombardy sunshine. Lights out. The <strong style="color:var(--red);">RED FERRARI</strong> explodes like a thunderclap — and this time, nobody catches it.</p>
          <p class="art-p">Lap after lap, Romain drove like every corner was his last chance. Full throttle through the Parabolica. Precision at Lesmo. Attack at the chicanes. This was the race of his life, an ode to Ferrari on sacred ground. The 2 bonus points for the last race — earned a hundred times over.</p>
          <p class="art-p">But behind the scenes, another destiny was sealing: <strong style="color:var(--blue);">Basile</strong>, solid as a rock, finished 2nd, banking the 6 points needed to take the crown. <strong style="color:var(--gold);">Basile is 1961 Champion — 24 pts vs 20.</strong> Strategy over momentum. The Pokémon trainer beat the Prancing Horse.</p>
          <div class="fact-box">
            <div class="fact-t">🎖️ RACE FACTS</div>
            <div class="fact-grid">
              <div class="fact-item"><div class="fact-dot" style="background:var(--red);"></div><div class="fact-txt"><strong>Winner:</strong> Romain (Ferrari) — in front of the screaming Tifosi 🔥🇮🇹</div></div>
              <div class="fact-item"><div class="fact-dot" style="background:var(--blue);"></div><div class="fact-txt"><strong>1961 Champion:</strong> Basile (POKE) — 24 pts, title clinched 🏆</div></div>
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

# Find the Italy teaser (use what's actually in file)
old_italy_teaser_start = '    <div style="margin-top:24px;background:rgba(44,92,232,.07);border:1px solid rgba(44,92,232,.22);border-radius:8px;padding:16px 20px;">'
# Get content between old_italy_teaser_start and </div></div></div>
pos = content.find(old_italy_teaser_start)
if pos == -1:
    changes.append("Italy teaser: not found ❌")
else:
    # Find closing </div> of the teaser block (the outer div)
    # We need to close 2 nested divs: 1 inner content div + 1 outer div
    # The outer div ends with </div>\n\n\n    </div>\n\n\n  </div>
    # Let's find the next closing tag pattern
    end_marker = '\n\n\n    </div>\n\n\n\n\n\n  </div>\n\n\n\n'
    end_pos = content.find(end_marker, pos)
    if end_pos == -1:
        # Try alternative ending
        changes.append(f"Italy teaser end: not found ❌ (start at {pos})")
    else:
        old_block = content[pos:end_pos + len(end_marker)]
        new_1965_teaser = '''    <div style="margin-top:24px;background:rgba(240,190,48,.07);border:1px solid rgba(240,190,48,.28);border-radius:8px;padding:16px 20px;">




      <div style="font-family:'Bebas Neue',sans-serif;font-size:.75rem;letter-spacing:4px;color:var(--gold);margin-bottom:6px;">




        <span class="fr">🏆 SAISON 1961 TERMINÉE · PROCHAIN : CHAMPIONNAT 1965</span>




        <span class="en">🏆 SEASON 1961 COMPLETE · NEXT: 1965 CHAMPIONSHIP</span>




      </div>




      <div style="font-size:.86rem;color:rgba(255,255,255,.6);line-height:1.7;">




        <span class="fr">Basile est champion 1961 ! La prochaine aventure : le Championnat 1965 · Extension Tunnel Vision · Espagne &amp; Pays-Bas.</span>




        <span class="en">Basile is the 1961 champion! Next adventure: the 1965 Championship · Tunnel Vision expansion · Spain &amp; Netherlands.</span>




      </div>




    </div>'''
        replacement = race3_article + '\n' + new_1965_teaser + '\n\n\n\n\n\n  </div>\n\n\n\n'
        content = content[:pos] + replacement + content[end_pos + len(end_marker):]
        changes.append("News Race3 + teaser ✅")

# ============================================================
# 6. Header year chips: 1961 on → off✅, add 1965
# ============================================================
old_year = '        <span class="y-chip on">1961</span><span class="y-sep">›</span>\n\n\n\n\n\n        <span class="y-chip off">1962</span><span class="y-sep">›</span>\n\n\n\n\n        <span class="y-chip off">1963</span>'
new_year = '        <span class="y-chip off">1961 ✅</span><span class="y-sep">›</span>\n\n\n\n\n\n        <span class="y-chip off">1962</span><span class="y-sep">›</span>\n\n\n\n\n        <span class="y-chip off">1963</span><span class="y-sep">›</span>\n\n\n\n\n        <span class="y-chip on">1965 🔥</span>'
count = content.count(old_year)
if count == 1:
    content = content.replace(old_year, new_year)
    changes.append("Header year chips ✅")
else:
    # Try reading exact chars
    pos = content.find('        <span class="y-chip on">1961</span>')
    if pos != -1:
        # Find end of the chips section by looking for 1963 chip
        end_pat = '        <span class="y-chip off">1963</span>'
        end_pos = content.find(end_pat, pos)
        if end_pos != -1:
            end_pos += len(end_pat)
            old_section = content[pos:end_pos]
            new_section = '        <span class="y-chip off">1961 ✅</span><span class="y-sep">›</span>' + old_section[len('        <span class="y-chip on">1961</span><span class="y-sep">›</span>'):end_pos - pos - len(end_pat) + len('        <span class="y-chip off">1963</span>')] + '        <span class="y-chip off">1963</span><span class="y-sep">›</span>\n\n\n\n\n        <span class="y-chip on">1965 🔥</span>'
            content = content[:pos] + new_section + content[end_pos:]
            changes.append("Header year chips (dynamic) ✅")
        else:
            changes.append(f"Header year chips 1963 end not found ❌")
    else:
        changes.append(f"Header year chips: {count} matches ❌")

# ============================================================
# 7. Circuits — append Spain + Netherlands pages after France closing div
# ============================================================
# France page ends at line 5862 with:
#   </div>
# Then </div> closes panel-circuits, then we have </main>
# Pattern: find unique France circ-desc en ending + closing tags

old_circ_end = '''    <div class="circ-desc en">The monster. The longest circuit in the championship, threading through the country roads of the Sarthe valley between hedgerows and sleeping villages. The Hunaudières straight — over 6 km at full throttle — is a fire trial for engines and nerves alike. The technical Forest corners, Indianapolis, and the two Porsche corners are fearsome traps for the unwary. Audrey and her BULBI feel at home here: the engine music on this track sounds like a score composed just for them.</div>




  </div>




</div>


</main>'''

new_circ_end = '''    <div class="circ-desc en">The monster. The longest circuit in the championship, threading through the country roads of the Sarthe valley between hedgerows and sleeping villages. The Hunaudières straight — over 6 km at full throttle — is a fire trial for engines and nerves alike. The technical Forest corners, Indianapolis, and the two Porsche corners are fearsome traps for the unwary. Audrey and her BULBI feel at home here: the engine music on this track sounds like a score composed just for them.</div>




  </div>




  <!-- MONTJUÏC (SPAIN 1965) -->
  <div class="circ-page" id="circ-spain">
    <div class="circ-hero">
      <img src="circuit-spain.jpg" alt="Montjuïc" onerror="this.style.display='none';this.nextElementSibling.style.display='flex'">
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
      <img src="circuit-netherlands.jpg" alt="Zandvoort" onerror="this.style.display='none';this.nextElementSibling.style.display='flex'">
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




</div>


</main>'''

content, msg = do_replace("Circuits Spain+Netherlands pages", old_circ_end, new_circ_end); changes.append(msg)

# ============================================================
# WRITE FILE
# ============================================================
with open(fpath, encoding="utf-8", mode="w") as f:
    f.write(content)

print("\n=== FIX RESULTS ===")
ok = sum(1 for c in changes if "✅" in c)
fail = sum(1 for c in changes if "❌" in c)
for c in changes:
    print(f"  {'✅' if '✅' in c else '❌'} {c}")
print(f"\n{ok} OK / {fail} FAILED / {len(changes)} total")
