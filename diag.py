f = r'c:\Users\rgaspard\Documents\Perso\heat\index.html'
with open(f, encoding='utf-8') as fp:
    html = fp.read()

# Hero Romain P4
idx = html.find('>P4<')
print('P4 occurrences:')
while idx >= 0:
    print(repr(html[max(0,idx-80):idx+100]))
    print('---')
    idx = html.find('>P4<', idx+1)

print()
# Calendar R2 - search around USA/Watkins
idx = html.find('Watkins')
while idx >= 0:
    print('WATKINS at', idx, ':', repr(html[max(0,idx-150):idx+200]))
    print('---')
    idx = html.find('Watkins', idx+1)

print()
# nxt-cta
idx = html.find('nxt-cta')
while idx >= 0:
    print('NXT-CTA:', repr(html[idx:idx+100]))
    idx = html.find('nxt-cta', idx+1)
