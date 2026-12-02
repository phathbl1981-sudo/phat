import struct,zlib,os,shutil
os.makedirs('public',exist_ok=True)
for f in ('index.html','manifest.json','sw.js'):
    shutil.copy(f,'public/'+f)
def chunk(t,d):
    return struct.pack('>I',len(d))+t+d+struct.pack('>I',zlib.crc32(t+d)&0xffffffff)
def white(x,y):
    if (238<=x<=274 and 87<=y<=207) or (196<=x<=316 and 129<=y<=165): return True
    u=abs(x-256)
    if 6<=u<=174:
        top=225+26*(1-u/174)**2-12*(u/174)*(1-u/174)
        bottom=381+32*(1-u/174)**2
        return top<=y<=bottom
    return False
for n in (180,192,512):
    raw=bytearray()
    for j in range(n):
        raw.append(0)
        for i in range(n):
            k=sum(white((i+a)*512/n,(j+b)*512/n) for a in (.25,.75) for b in (.25,.75))/4
            raw.extend(round(v+(255-v)*k) for v in (8,127,125))
    png=b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>IIBBBBB',n,n,8,2,0,0,0))+chunk(b'IDAT',zlib.compress(raw))+chunk(b'IEND',b'')
    open('public/book-icon-%d.png'%n,'wb').write(png)
