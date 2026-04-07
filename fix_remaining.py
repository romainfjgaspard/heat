#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import re

fpath = r"c:\Users\rgaspard\Documents\Perso\heat\index.html"
with open(fpath, encoding="utf-8") as f:
    content = f.read()

changes = []

# ===========================================================
# 1. STANDINGS TBODY — reorder rows + add R2 column
# ===========================================================
# The file uses \n\n\n\n (4 newlines / 3 blank lines) between elements.
# We replace the entire <tbody>…</tbody> block.

# Build the new rows using the exact blank-line spacing visible in the file
NL = "\n\n\n\n"  # 4 newlines = 3 blank lines separating elements

def row(tr_class, rk_class, rk, dot_color, name_html, car, r1, r2, pts):
    tc = f' class="{tr_class}"' if tr_class else ""
    return (
        f"          <tr{tc}>{NL}"
        f"            <td><div class=\"rk{' ' + rk_class if rk_class else ''}\">{rk}</div></td>{NL}"
        f"            <td><div class=\"dc-row\"><div class=\"dc-dot\" style=\"background:var(--{dot_color});\"></div>"
        f"<div>{name_html}</div></div></td>{NL}"
        f"            <td class=\"r-c\">{r1}</td>"
        f"<td class=\"r-c\">{r2}</td>"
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
    + row("rb", "g", "1", "blue", basile_name, "", "🥇 9", "🥇 9", "18") + NL
    + row("rr", "",  "2", "red",  romain_name, "", "4e · 3", "🥈 6", "9") + NL
    + row("",   "",  "3", "blk",  diane_name,  "", "🥉 4", "🥉 4", "8") + NL
    + row("",   "",  "4", "grn",  audrey_name, "", "🥈 6", "5e · 2", "8") + NL
    + row("",   "",  "5", "ylw",  barnabe_name,"", "5e · 2", "4e · 3", "5") + NL
    + "        </tbody>"
)

tbody_pattern = re.compile(r'        <tbody>.*?        </tbody>', re.DOTALL)
matches = tbody_pattern.findall(content)
if len(matches) == 1:
    content = tbody_pattern.sub(tbody_new, content)
    changes.append(f"tbody reordered + R2 column added ✅")
else:
    changes.append(f"tbody: found {len(matches)} matches — SKIPPED ❌")

# ===========================================================
# 2. CALENDAR R2 CARD — next → done, add winner, fix badges
# ===========================================================
# Find the complete R2 cal-card block
r2_start_tag = '<div class="cal-card next"><div class="cc-rn">R2</div><div class="cc-flag">🇺🇸</div>'
r2_start = content.find(r2_start_tag)
if r2_start != -1:
    # Locate the end: find the </div> that closes this cal-card
    # The cal-card div is a top-level block; find its matching close </div>
    # Strategy: scan forward counting <div> opens and </div> closes from r2_start
    depth = 0
    i = r2_start
    while i < len(content):
        if content[i:i+5] == '<div ':
            depth += 1
            i += 5
        elif content[i:i+4] == '<div':
            depth += 1
            i += 4
        elif content[i:i+6] == '</div>':
            depth -= 1
            if depth == 0:
                r2_end = i + 6
                break
            i += 6
        else:
            i += 1
    
    old_block = content[r2_start:r2_end]
    print(f"R2 old block ({len(old_block)} chars):\n{repr(old_block[:200])}\n")

    # Build replacement — keep same blank-line format
    new_r2 = (
        '<div class="cal-card done"><div class="cc-rn">R2</div><div class="cc-flag">🇺🇸</div>'
        + NL
        + '        <div class="cc-name fr">États-Unis</div><div class="cc-name en">United States</div>'
        + NL
        + '        <div class="cc-circ">Watkins Glen · New York</div>'
        + NL
        + '        <div class="cc-winner"><div class="cc-wd" style="background:var(--blue);"></div>'
        + '<span class="fr">Vainqueur : Basile</span><span class="en">Winner: Basile</span></div>'
        + NL
        + '        <div class="cc-badge done fr">✅ Terminée</div>'
        + '<div class="cc-badge done en">✅ Completed</div>'
        + NL
        + '      </div>'
    )

    content = content[:r2_start] + new_r2 + content[r2_end:]
    changes.append("Calendar R2 card → done ✅")
else:
    changes.append("Calendar R2 start NOT FOUND ❌")

# ===========================================================
# 3. NXT-CTA text — "Démarrez vos moteurs" → "Monza ou rien"
# ===========================================================
old_fr = "Démarrez vos moteurs ! 🏁"
new_fr = "Monza ou rien ! 🏁🇮🇹"
old_en = "Start Your Engines! 🏁"
new_en = "Monza or bust! 🏁🇮🇹"

if content.count(old_fr) == 1:
    content = content.replace(old_fr, new_fr)
    changes.append("nxt-cta FR ✅")
else:
    changes.append(f"nxt-cta FR: {content.count(old_fr)} matches ❌")

if content.count(old_en) == 1:
    content = content.replace(old_en, new_en)
    changes.append("nxt-cta EN ✅")
else:
    changes.append(f"nxt-cta EN: {content.count(old_en)} matches ❌")

# ===========================================================
# Write back
# ===========================================================
with open(fpath, encoding="utf-8", mode="w") as f:
    f.write(content)

print("\nResults:")
for c in changes:
    print(" ", c)
