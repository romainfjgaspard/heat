#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Update index.html with Race 2 (USA) results."""

f = r'c:\Users\rgaspard\Documents\Perso\heat\index.html'
with open(f, encoding='utf-8') as fp:
    html = fp.read()

orig_len = len(html)

def rep(old, new, count=1, label=''):
    global html
    n = html.count(old)
    if n == 0:
        print(f'  WARNING NOT FOUND: {label or old[:60]}')
        return
    if n > 1:
        print(f'  WARNING {n} matches: {label or old[:60]}')
    html = html.replace(old, new, count)
    print(f'  OK ({n} found): {label or old[:60]:.60s}')

# ─────────────────────────────────────────────────────────────
# BATCH 1 – PANEL-LIVE HERO
# ─────────────────────────────────────────────────────────────
print('\n=== BATCH 1: HERO ===')

rep('? SAISON EN COURS</span><span class="en">? SEASON IN PROGRESS',
    '🏁 SAISON EN COURS</span><span class="en">🏁 SEASON IN PROGRESS',
    label='hero eyebrow')

rep('<span class="pdot next"></span>🇺🇸 USA',
    '<span class="pdot done"></span>🇺🇸 USA',
    label='progress USA next->done')

rep('<span class="pdot todo"></span><span class="fr">🇮🇹 Italie</span>',
    '<span class="pdot next"></span><span class="fr">🇮🇹 Italie</span>',
    label='progress Italy todo->next')

rep('<div class="hs-pt">9 PTS · POKE</div>',
    '<div class="hs-pt">18 PTS · POKE</div>',
    label='hero Basile pts 9->18')

rep('>P4</div>\n\n\n\n        <div class="hs-n" style="color:var(--red);">Romain',
    '>P2</div>\n\n\n\n        <div class="hs-n" style="color:var(--red);">Romain',
    label='hero Romain P4->P2')

rep('<div class="hs-pt">3 PTS · FERRARI</div>',
    '<div class="hs-pt">9 PTS · FERRARI</div>',
    label='hero Romain pts 3->9')

# ─────────────────────────────────────────────────────────────
# BATCH 2 – STANDINGS TABLE (panel-live)
# ─────────────────────────────────────────────────────────────
print('\n=== BATCH 2: STANDINGS TABLE ===')

rep('<span class="fr">Après Course 1 · Grande-Bretagne · 1961</span><span class="en">After Race 1 · Great Britain · 1961</span>',
    '<span class="fr">Après Course 2 · États-Unis · 1961</span><span class="en">After Race 2 · United States · 1961</span>',
    label='standings subtitle')

rep('<th style="width:70px;text-align:center;">R1</th>',
    '<th style="width:70px;text-align:center;">R1</th><th style="width:70px;text-align:center;">R2</th>',
    label='add R2 column header')

# Replace whole tbody - new order: Basile(18), Romain(9), Diane(8), Audrey(8), Barnabé(5)
old_tbody = '''          <tr class="rb">

            <td><div class="rk g">1</div></td>

            <td><div class="dc-row"><div class="dc-dot" style="background:var(--blue);"></div><div><div class="dn">Basile <span class="you" style="background:rgba(44,92,232,.22);color:var(--blue);">YOU</span></div><div class="dc-car-s">🚗 POKE</div></div></div></td>

            <td class="r-c">🥇 9</td><td class="pts-c">9</td>

          </tr>

          <tr>

            <td><div class="rk">2</div></td>

            <td><div class="dc-row"><div class="dc-dot" style="background:var(--grn);"></div><div><div class="dn">Audrey</div><div class="dc-car-s">🌿 BULBI</div></div></div></td>

            <td class="r-c">🥈 6</td><td class="pts-c">6</td>

          </tr>

          <tr>

            <td><div class="rk">3</div></td>

            <td><div class="dc-row"><div class="dc-dot" style="background:var(--blk);"></div><div><div class="dn">Diane</div><div class="dc-car-s">🌲 FORÊT NOIRE</div></div></div></td>

            <td class="r-c">🥉 4</td><td class="pts-c">4</td>

          </tr>

          <tr class="rr">

            <td><div class="rk">4</div></td>

            <td><div class="dc-row"><div class="dc-dot" style="background:var(--red);"></div><div><div class="dn">Romain <span class="you" style="background:rgba(224,40,40,.22);color:var(--red);">YOU</span></div><div class="dc-car-s">🏎️ FERRARI</div></div></div></td>

            <td class="r-c">4e · 3</td><td class="pts-c">3</td>

          </tr>

          <tr>

            <td><div class="rk">5</div></td>

            <td><div class="dc-row"><div class="dc-dot" style="background:var(--ylw);"></div><div><div class="dn">Barnabé</div><div class="dc-car-s">🍋 LA TORPILLE DORÉE</div></div></div></td>

            <td class="r-c">5e · 2</td><td class="pts-c">2</td>

          </tr>'''

new_tbody = '''          <tr class="rb">

            <td><div class="rk g">1</div></td>

            <td><div class="dc-row"><div class="dc-dot" style="background:var(--blue);"></div><div><div class="dn">Basile <span class="you" style="background:rgba(44,92,232,.22);color:var(--blue);">YOU</span></div><div class="dc-car-s">🚗 POKE</div></div></div></td>

            <td class="r-c">🥇 9</td><td class="r-c">🥇 9</td><td class="pts-c">18</td>

          </tr>

          <tr class="rr">

            <td><div class="rk">2</div></td>

            <td><div class="dc-row"><div class="dc-dot" style="background:var(--red);"></div><div><div class="dn">Romain <span class="you" style="background:rgba(224,40,40,.22);color:var(--red);">YOU</span></div><div class="dc-car-s">🏎️ FERRARI</div></div></div></td>

            <td class="r-c">4e · 3</td><td class="r-c">🥈 6</td><td class="pts-c">9</td>

          </tr>

          <tr>

            <td><div class="rk">3</div></td>

            <td><div class="dc-row"><div class="dc-dot" style="background:var(--blk);"></div><div><div class="dn">Diane</div><div class="dc-car-s">🌲 FORÊT NOIRE</div></div></div></td>

            <td class="r-c">🥉 4</td><td class="r-c">🥉 4</td><td class="pts-c">8</td>

          </tr>

          <tr>

            <td><div class="rk">4</div></td>

            <td><div class="dc-row"><div class="dc-dot" style="background:var(--grn);"></div><div><div class="dn">Audrey</div><div class="dc-car-s">🌿 BULBI</div></div></div></td>

            <td class="r-c">🥈 6</td><td class="r-c">5e · 2</td><td class="pts-c">8</td>

          </tr>

          <tr>

            <td><div class="rk">5</div></td>

            <td><div class="dc-row"><div class="dc-dot" style="background:var(--ylw);"></div><div><div class="dn">Barnabé</div><div class="dc-car-s">🍋 LA TORPILLE DORÉE</div></div></div></td>

            <td class="r-c">5e · 2</td><td class="r-c">4e · 3</td><td class="pts-c">5</td>

          </tr>'''

# normalize newlines for matching
import re
html_norm = html.replace('\r\n', '\n')
old_norm = old_tbody.replace('\r\n', '\n')
if old_norm in html_norm:
    html = html_norm.replace(old_norm, new_tbody, 1)
    print('  OK: tbody replaced')
else:
    # Try to find with flexible whitespace
    print('  WARNING: tbody exact match failed, trying line-by-line...')
    # Check partial
    for check in ['<td class="r-c">🥇 9</td><td class="pts-c">9</td>',
                  '<td class="r-c">🥈 6</td><td class="pts-c">6</td>']:
        print(f'    "{check[:50]}" found: {check in html}')

# Commentary
rep('🔥 Romain accuse 6 pts de retard — 2 courses pour revenir !',
    '🔥 Basile file vers le titre — Romain doit tout gagner à Monza !',
    label='commentary FR')
rep('🔥 Romain trails by 6 points — 2 races left to make up ground!',
    '🔥 Basile leads by 9 pts — Romain must win everything at Monza!',
    label='commentary EN')

# ─────────────────────────────────────────────────────────────
# BATCH 3 – NEXT RACE TEASER (panel-live)
# ─────────────────────────────────────────────────────────────
print('\n=== BATCH 3: NEXT RACE TEASER ===')

old_nxt = '''      <div class="nxt-b">

        <div>

          <div class="nxt-lbl"><span class="fr">? PROCHAINE COURSE · MANCHE 2 sur 3</span><span class="en">? UP NEXT · RACE 2 OF 3</span></div>

          <div class="nxt-name">🇺🇸 <span class="fr">États-Unis</span><span class="en">United States</span></div>

          <div class="nxt-circ">Watkins Glen · New York · 1961</div>

          <div class="nxt-info fr"><strong style="color:var(--red);">Romain</strong> peut-il combler 6 pts sur sol américain ?<br><strong style="color:var(--blue);">Basile</strong> gardera-t-il son calme à Watkins Glen ?</div>

          <div class="nxt-info en">Can <strong style="color:var(--red);">Romain</strong> close the 6-point gap on American soil?<br>Will <strong style="color:var(--blue);">Basile</strong> keep his cool at The Glen?</div>

        </div>

        <div class="nxt-cta fr">Démarrez vos moteurs ! 🏁</div>

        <div class="nxt-cta en">Start Your Engines! 🏁</div>

      </div>'''

new_nxt = '''      <div class="nxt-b">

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

old_nxt_norm = old_nxt.replace('\r\n', '\n')
if old_nxt_norm in html:
    html = html.replace(old_nxt_norm, new_nxt, 1)
    print('  OK: next race teaser replaced')
else:
    # Fallback: simpler target
    rep('? PROCHAINE COURSE · MANCHE 2 sur 3</span><span class="en">? UP NEXT · RACE 2 OF 3',
        '🔜 PROCHAINE COURSE · MANCHE 3 sur 3</span><span class="en">🔜 UP NEXT · RACE 3 OF 3',
        label='nxt-lbl')
    rep('Watkins Glen · New York · 1961</div>',
        'Monza · Italie · 1961</div>',
        label='nxt-circ')
    rep('<div class="nxt-name">🇺🇸 <span class="fr">États-Unis</span><span class="en">United States</span></div>',
        '<div class="nxt-name">🇮🇹 <span class="fr">Italie · FINALE</span><span class="en">Italy · FINALE</span></div>',
        label='nxt-name')
    rep('Romain</strong> peut-il combler 6 pts sur sol américain ?<br><strong style="color:var(--blue);">Basile</strong> gardera-t-il son calme à Watkins Glen ?',
        'Romain</strong> doit tout donner — 9 pts de retard, 9 pts à prendre à Monza.<br><strong style="color:var(--blue);">Basile</strong> n\'a besoin que d\'une 2e place pour être champion !',
        label='nxt-info FR')
    rep("Can <strong style=\"color:var(--red);\">Romain</strong> close the 6-point gap on American soil?<br>Will <strong style=\"color:var(--blue);\">Basile</strong> keep his cool at The Glen?",
        "It's all or nothing for <strong style=\"color:var(--red);\">Romain</strong> — 9 points down, 9 to win at Monza.<br><strong style=\"color:var(--blue);\">Basile</strong> just needs a 2nd place to be champion!",
        label='nxt-info EN')
    rep('Démarrez vos moteurs ! 🏁</div>\n\n\n\n        <div class="nxt-cta en">Start Your Engines! 🏁</div>',
        'Monza ou rien ! 🏁🇮🇹</div>\n\n\n\n        <div class="nxt-cta en">Monza or bust! 🏁🇮🇹</div>',
        label='nxt-cta')

# ─────────────────────────────────────────────────────────────
# BATCH 4 – CALENDAR
# ─────────────────────────────────────────────────────────────
print('\n=== BATCH 4: CALENDAR ===')

rep('<div class="champ-pts"><span style="color:var(--blue);">Basile 9 pts</span> &nbsp;·&nbsp; <span style="color:var(--red);">Romain 3 pts</span></div>',
    '<div class="champ-pts"><span style="color:var(--blue);">Basile 18 pts</span> &nbsp;·&nbsp; <span style="color:var(--red);">Romain 9 pts</span></div>',
    label='calendar header pts')

rep('''<div class="cal-card next"><div class="cc-rn">R2</div><div class="cc-flag">🇺🇸</div>

        <div class="cc-name fr">États-Unis</div><div class="cc-name en">United States</div>

        <div class="cc-circ">Watkins Glen · New York</div>

        <div class="cc-badge next fr">? Prochaine</div><div class="cc-badge next en">? Next Race</div>

      </div>''',
    '''<div class="cal-card done"><div class="cc-rn">R2</div><div class="cc-flag">🇺🇸</div>

        <div class="cc-name fr">États-Unis</div><div class="cc-name en">United States</div>

        <div class="cc-circ">Watkins Glen · New York</div>

        <div class="cc-badge done fr">✅ Terminée</div><div class="cc-badge done en">✅ Completed</div>

        <div class="cc-winner"><div class="cc-wd" style="background:var(--blue);"></div><span class="fr">Vainqueur : Basile</span><span class="en">Winner: Basile</span></div>

      </div>''',
    label='calendar R2 next->done')

rep('<div class="cal-card todo"><div class="cc-rn">R3</div><div class="cc-flag">🇮🇹</div>',
    '<div class="cal-card next"><div class="cc-rn">R3</div><div class="cc-flag">🇮🇹</div>',
    label='calendar R3 todo->next')

rep('<div class="cc-badge todo fr">À venir</div><div class="cc-badge todo en">Upcoming</div>',
    '<div class="cc-badge next fr">🔜 Prochaine</div><div class="cc-badge next en">🔜 Next Race</div>',
    label='calendar R3 badge todo->next')

# ─────────────────────────────────────────────────────────────
# BATCH 5 – NEWS PANEL
# ─────────────────────────────────────────────────────────────
print('\n=== BATCH 5: NEWS PANEL ===')

rep('<span class="fr">1 course disputée</span><span class="en">1 race completed</span>',
    '<span class="fr">2 courses disputées</span><span class="en">2 races completed</span>',
    label='news race count')

rep('<button class="rh-toggle open" onclick="toggleRH(1)">',
    '<button class="rh-toggle" onclick="toggleRH(1)">',
    label='collapse race 1 toggle')

rep('<div class="rh-content open" id="rh-content-1">',
    '<div class="rh-content" id="rh-content-1">',
    label='collapse race 1 content')

rep('<div class="rh-arrow">?</div>',
    '<div class="rh-arrow">▾</div>',
    label='fix rh-arrow corrupted ?')

RACE2_BLOCK = '''
    <!-- RACE 2 -->
    <div class="rh-item" id="rh-2">
      <button class="rh-toggle open" onclick="toggleRH(2)">
        <div class="rh-rn"><span class="fr">MANCHE 2</span><span class="en">RACE 2</span></div>
        <div class="rh-flag">🇺🇸</div>
        <div class="rh-info">
          <div class="rh-nm"><span class="fr">États-Unis</span><span class="en">United States</span></div>
          <div class="rh-win"><span class="fr">Vainqueur : </span><span class="en">Winner: </span><span>Basile / POKE 🥇</span></div>
        </div>
        <div class="rh-badge">1961</div>
        <div class="rh-arrow">▾</div>
      </button>
      <div class="rh-content open" id="rh-content-2">

        <!-- FR REPORT -->
        <div class="fr">
          <div class="art-hdr-sm">
            <div class="art-tag">🇺🇸 RAPPORT DE COURSE · MANCHE 2 · SAISON 1961</div>
            <div class="art-title-sm">La Pluie Joue Pour POKE<br><span style="color:var(--gold);">à Watkins Glen</span></div>
            <div class="art-meta">Watkins Glen · New York · 1961 · Manche 2/3</div>
          </div>
          <div class="circuit-img-wrap">
            <img src="circuit-usa.jpg" alt="Watkins Glen" onerror="this.style.display=\'none\';this.nextElementSibling.style.display=\'block\'">
            <div class="circuit-placeholder" style="display:none;"><div class="ci-icon">🗺️</div><div class="ci-txt">📸 Déposez <strong>circuit-usa.jpg</strong> ici</div></div>
          </div>
          <p class="art-lead">Les nuages noirs au-dessus de Watkins Glen auraient pu appartenir à n'importe qui. Dès que les feux se sont éteints, la <strong style="color:var(--red);">FERRARI ROUGE</strong> a encore explosé en tête — Romain, fulgurant, infaillible au départ. Sauf que la pluie ne connaît pas la différence entre un départ foudroyant et une victoire.</p>
          <p class="art-p">Virage après virage, la piste détrempée a réduit les marges. <strong style="color:var(--blue);">Basile</strong>, comme chez lui sur sol américain — entouré de ses amis du 4th grade de San Francisco installés dans les tribunes — a piloté avec une sérénité déconcertante. La pluie était son alliée. La victoire, son destin. <strong>BLEU gagne encore ! 🏁</strong></p>
          <p class="art-p" style="background:rgba(240,190,48,.07);border-left:3px solid var(--gold);padding:10px 14px;border-radius:4px;font-size:.82rem;">🎳🏀 <strong>Après la victoire :</strong> Basile et ses amis ont fêté ça au bowling de San Francisco avant d'aller voir les Warriors jouer au Chase Center. Une soirée légendaire pour une victoire légendaire.</p>
          <div class="fact-box">
            <div class="fact-t">🎖️ FAITS DE COURSE</div>
            <div class="fact-grid">
              <div class="fact-item"><div class="fact-dot" style="background:var(--red);"></div><div class="fact-txt"><strong>Meilleur départ :</strong> Romain (Ferrari) — encore une fusée sous la pluie 🚀🌧️</div></div>
              <div class="fact-item"><div class="fact-dot" style="background:var(--blue);"></div><div class="fact-txt"><strong>Maître de la pluie :</strong> Basile (POKE) — comme à la maison aux États-Unis 🌧️🏆</div></div>
              <div class="fact-item"><div class="fact-dot" style="background:var(--blk);"></div><div class="fact-txt"><strong>Régulière :</strong> Diane (Forêt Noire) — P3 implacable pour la 2e fois ⚫</div></div>
            </div>
          </div>
          <div class="art-h2">🏁 Classement final</div>
          <div style="display:flex;flex-direction:column;gap:6px;">
            <div class="rrow p1"><span class="med">🥇</span><div class="rdot" style="background:var(--blue);"></div><div class="ri"><div class="rn">Basile</div><div class="rc">POKE</div></div><span class="rpt">9 pts</span></div>
            <div class="rrow"><span class="med">🥈</span><div class="rdot" style="background:var(--red);"></div><div class="ri"><div class="rn">Romain</div><div class="rc">FERRARI</div></div><span class="rpt">6 pts</span></div>
            <div class="rrow"><span class="med">🥉</span><div class="rdot" style="background:var(--blk);"></div><div class="ri"><div class="rn">Diane</div><div class="rc">FORÊT NOIRE</div></div><span class="rpt">4 pts</span></div>
            <div class="rrow"><span class="rpos">4</span><div class="rdot" style="background:var(--ylw);"></div><div class="ri"><div class="rn">Barnabé Cornichon</div><div class="rc">LA TORPILLE DORÉE</div></div><span class="rpt">3 pts</span></div>
            <div class="rrow"><span class="rpos">5</span><div class="rdot" style="background:var(--grn);"></div><div class="ri"><div class="rn">Audrey</div><div class="rc">BULBI</div></div><span class="rpt">2 pts</span></div>
          </div>
        </div>

        <!-- EN REPORT -->
        <div class="en">
          <div class="art-hdr-sm">
            <div class="art-tag">🇺🇸 RACE REPORT · ROUND 2 · SEASON 1961</div>
            <div class="art-title-sm">Rain Plays for POKE<br><span style="color:var(--gold);">at Watkins Glen</span></div>
            <div class="art-meta">Watkins Glen · New York · 1961 · Round 2/3</div>
          </div>
          <div class="circuit-img-wrap">
            <img src="circuit-usa.jpg" alt="Watkins Glen" onerror="this.style.display=\'none\';this.nextElementSibling.style.display=\'block\'">
            <div class="circuit-placeholder" style="display:none;"><div class="ci-icon">🗺️</div><div class="ci-txt">📸 Drop <strong>circuit-usa.jpg</strong> here</div></div>
          </div>
          <p class="art-lead">Dark clouds hung over Watkins Glen, but nobody told Romain. The <strong style="color:var(--red);">RED FERRARI</strong> launched like a rocket — again — the kind of start that makes everyone run out of adjectives. But a blazing start counts for nothing when the rain comes down and levels the field.</p>
          <p class="art-p">Lap after lap, the soaked track tightened every margin. <strong style="color:var(--blue);">Basile</strong>, back on American soil that feels like home — with his San Francisco 4th-grade crew cheering from the grandstands — drove with eerie, infuriating calm. The rain was his ally. The win was his destiny. <strong>BLUE wins again! 🏁</strong></p>
          <p class="art-p" style="background:rgba(240,190,48,.07);border-left:3px solid var(--gold);padding:10px 14px;border-radius:4px;font-size:.82rem;">🎳🏀 <strong>After the win:</strong> Basile and crew celebrated at a San Francisco bowling alley, then caught the Warriors at Chase Center. A legendary night for a legendary drive.</p>
          <div class="fact-box">
            <div class="fact-t">🎖️ RACE FACTS</div>
            <div class="fact-grid">
              <div class="fact-item"><div class="fact-dot" style="background:var(--red);"></div><div class="fact-txt"><strong>Best Start:</strong> Romain (Ferrari) — rocket launch, again, in the rain 🚀🌧️</div></div>
              <div class="fact-item"><div class="fact-dot" style="background:var(--blue);"></div><div class="fact-txt"><strong>Rain Master:</strong> Basile (POKE) — right at home in the USA 🌧️🏆</div></div>
              <div class="fact-item"><div class="fact-dot" style="background:var(--blk);"></div><div class="fact-txt"><strong>Consistent:</strong> Diane (Forêt Noire) — ruthless P3 for the second time ⚫</div></div>
            </div>
          </div>
          <div class="art-h2">🏁 Final Classification</div>
          <div style="display:flex;flex-direction:column;gap:6px;">
            <div class="rrow p1"><span class="med">🥇</span><div class="rdot" style="background:var(--blue);"></div><div class="ri"><div class="rn">Basile</div><div class="rc">POKE</div></div><span class="rpt">9 pts</span></div>
            <div class="rrow"><span class="med">🥈</span><div class="rdot" style="background:var(--red);"></div><div class="ri"><div class="rn">Romain</div><div class="rc">FERRARI</div></div><span class="rpt">6 pts</span></div>
            <div class="rrow"><span class="med">🥉</span><div class="rdot" style="background:var(--blk);"></div><div class="ri"><div class="rn">Diane</div><div class="rc">FORÊT NOIRE</div></div><span class="rpt">4 pts</span></div>
            <div class="rrow"><span class="rpos">4</span><div class="rdot" style="background:var(--ylw);"></div><div class="ri"><div class="rn">Barnabé Cornichon</div><div class="rc">LA TORPILLE DORÉE</div></div><span class="rpt">3 pts</span></div>
            <div class="rrow"><span class="rpos">5</span><div class="rdot" style="background:var(--grn);"></div><div class="ri"><div class="rn">Audrey</div><div class="rc">BULBI</div></div><span class="rpt">2 pts</span></div>
          </div>
        </div>

      </div>
    </div>'''

OLD_PLACEHOLDER = '    <!-- Add Race 2 here after USA is played — copy the rh-item block above -->'
rep(OLD_PLACEHOLDER, RACE2_BLOCK, label='insert Race 2 news block')

# Italy teaser in news
rep('<span class="fr">PROCHAINE ? MANCHE 2 · ÉTATS-UNIS · WATKINS GLEN</span>',
    '<span class="fr">PROCHAINE 🔜 MANCHE 3 · ITALIE · MONZA</span>',
    label='news Italy teaser FR')
rep('<span class="en">UP NEXT ? RACE 2 · UNITED STATES · WATKINS GLEN</span>',
    '<span class="en">UP NEXT 🔜 RACE 3 · ITALY · MONZA</span>',
    label='news Italy teaser EN')
rep('Romain peut-il renverser la situation sur sol américain ? Basile, serein comme un Pokédex national, chassera sa deuxième victoire consécutive.',
    'Romain doit tout miser sur Monza — 9 pts à reprendre, une seule course. Basile n\'a besoin que d\'une 2e place pour être champion 1961.',
    label='news Italy teaser body FR')
rep("Can Romain find his rhythm on American soil? Basile, as serene as a national Pokédex, will be hunting for his second consecutive win.",
    "Romain needs to win everything at Monza — 9 points to make up, one race left. Basile only needs a 2nd place to clinch the 1961 title.",
    label='news Italy teaser body EN')

# ─────────────────────────────────────────────────────────────
# BATCH 6 – CIRCUITS PANEL
# ─────────────────────────────────────────────────────────────
print('\n=== BATCH 6: CIRCUITS PANEL ===')

rep('<div class="circ-status-badge next">🔜 <span class="fr">Prochaine course !</span><span class="en">Next race!</span></div>',
    '<div class="circ-status-badge done">✅ <span class="fr">Disputée · Vainqueur : Basile 🥇</span><span class="en">Completed · Winner: Basile 🥇</span></div>',
    label='circuit USA badge next->done')

rep('<div class="circ-status-badge upcoming">🕒 <span class="fr">À venir · Manche finale 1961</span><span class="en">Upcoming · 1961 Final Round</span></div>',
    '<div class="circ-status-badge next">🔜 <span class="fr">Prochaine course · Manche finale 1961</span><span class="en">Next Race · 1961 Final Round</span></div>',
    label='circuit Italy badge upcoming->next')

# ─────────────────────────────────────────────────────────────
# BATCH 7 – GARAGE DRIVER CARDS
# ─────────────────────────────────────────────────────────────
print('\n=== BATCH 7: GARAGE CARDS ===')

# Basile
rep('>P1 · 9 PTS</span></div>',
    '>P1 · 18 PTS</span></div>',
    label='Basile standing 9->18')
rep('>1 🇬🇧</span></div>',
    '>2 🇬🇧🇺🇸</span></div>',
    label='Basile wins +USA')

# Romain
rep('>P4 · 3 PTS</span></div>',
    '>P2 · 9 PTS</span></div>',
    label='Romain standing P4·3->P2·9')

# Audrey
rep('>P2 · 6 PTS</span></div>',
    '>P4 · 8 PTS</span></div>',
    label='Audrey standing P2·6->P4·8')

# Diane
rep('>P3 · 4 PTS</span></div>',
    '>P3 · 8 PTS</span></div>',
    label='Diane standing P3·4->P3·8')

# Barnabé
rep('>P5 · 2 PTS</span></div>',
    '>P5 · 5 PTS</span></div>',
    label='Barnabé standing P5·2->P5·5')

# Also update Romain's race 2 result in his card - add Race 2 wins section
rep('<span class="dc-sv" style="color:var(--red);">P2 · 9 PTS</span></div>',
    '<span class="dc-sv" style="color:var(--red);">P2 · 9 PTS</span></div>',
    label='Romain card no-op (pts already set)')

# ─────────────────────────────────────────────────────────────
# BATCH 8 – MISC FIXES (remaining corrupted ? in key places)
# ─────────────────────────────────────────────────────────────
print('\n=== BATCH 8: MISC FIXES ===')

rep('<div class="cc-badge done fr">? Terminée</div><div class="cc-badge done en">? Completed</div>',
    '<div class="cc-badge done fr">✅ Terminée</div><div class="cc-badge done en">✅ Completed</div>',
    label='calendar R1 badge fix ? -> ✅')

# ─────────────────────────────────────────────────────────────
print(f'\nOriginal size: {orig_len} bytes')
print(f'New size: {len(html)} bytes')
print(f'Delta: +{len(html)-orig_len} bytes')

with open(f, 'w', encoding='utf-8') as fp:
    fp.write(html)
print('File written OK.')
