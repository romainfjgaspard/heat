f=open('index.html',encoding='utf-8')
c=f.read()
f.close()
# Find hero-title in body
idx1 = c.find('hero-title')
# skip CSS occurrence
idx2 = c.find('hero-title', idx1+100)
print("hero-title body:", repr(c[idx2-10:idx2+350]))
print()

# Hero card P1
idx3 = c.find('hs-card')
idx4 = c.find('hs-card', idx3+100)  # skip CSS
print("hs-card body:", repr(c[idx4-5:idx4+250]))
print()

# nxt-b in body
idx5 = c.find('nxt-b')
idx6 = c.find('nxt-b', idx5+100)
idx7 = c.find('nxt-b', idx6+100)
print("nxt-b body:", repr(c[idx7-8:idx7+50]))
print()

# Cal next R3
idx8 = c.find('cal-card next')
print("cal-card next:", repr(c[idx8-5:idx8+200]))
print()

# France circ desc end
idx9 = c.find('Audrey and her BULBI feel at home here')
print("France desc:", repr(c[idx9+50:idx9+250]))
