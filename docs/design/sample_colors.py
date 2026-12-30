import struct, zlib, sys

def read_png(path):
    d = open(path,'rb').read()
    assert d[:8] == b'\x89PNG\r\n\x1a\n'
    pos = 8; idat = b''; w=h=bd=ct=None
    while pos < len(d):
        ln = struct.unpack('>I', d[pos:pos+4])[0]; typ = d[pos+4:pos+8]; data = d[pos+8:pos+8+ln]; pos += 12+ln
        if typ == b'IHDR':
            w,h,bd,ct,_,_,_ = struct.unpack('>IIBBBBB', data)
        elif typ == b'IDAT': idat += data
        elif typ == b'IEND': break
    assert bd == 8 and ct in (2,6), (bd,ct)
    bpp = 3 if ct == 2 else 4
    raw = zlib.decompress(idat)
    stride = w*bpp
    out = bytearray(h*stride)
    p = 0
    for y in range(h):
        f = raw[p]; p += 1
        row = raw[p:p+stride]; p += stride
        off = y*stride
        prev = out[off-stride:off] if y else bytes(stride)
        cur = out[off:off+stride]
        for i in range(stride):
            a = cur[i-bpp] if i >= bpp else 0
            b = prev[i]
            c = prev[i-bpp] if i >= bpp else 0
            x = row[i]
            if f == 1: v = x + a
            elif f == 2: v = x + b
            elif f == 3: v = x + ((a+b)//2)
            elif f == 4:
                pp = a+b-c; pa=abs(pp-a); pb=abs(pp-b); pc=abs(pp-c)
                pr = a if (pa<=pb and pa<=pc) else (b if pb<=pc else c)
                v = x + pr
            else: v = x
            cur[i] = v & 0xff
        out[off:off+stride] = cur
    return w,h,bpp,out

def px(img, x, y):
    w,h,bpp,out = img
    i = (y*w+x)*bpp
    return '#%02x%02x%02x' % (out[i],out[i+1],out[i+2])

for path, pts in [
    ('cue-own-1.png', [('chat_bg',632,1200),('bubble',400,2050),('selected_pill',250,2580),('nav_bg',600,2580),('chip',120,1960)]),
    ('cue-profile.png',[('page_bg',632,350),('card_white',632,900),('upgrade_btn',1050,1970),('selected_pill',795,2580)]),
]:
    im = read_png(path)
    print(path, im[0], im[1])
    for name,x,y in pts:
        print(' ', name, (x,y), px(im,x,y))
