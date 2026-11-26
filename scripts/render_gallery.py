from pathlib import Path
from PIL import Image, ImageDraw
import numpy as np

out=Path("render-output")
out.mkdir(exist_ok=True)
preview=Path("docs/generated")
preview.mkdir(parents=True,exist_ok=True)
names=["Mandelbrot_set","julia","boat","negarg","absimag","absreal","argabsreal"]
axis=np.linspace(-2,2,640)
plane=axis[None,:]+1j*axis[::-1,None]
gallery=Image.new("RGB",(4*320,2*344),"#161b22")
draw=ImageDraw.Draw(gallery)
for i,name in enumerate(names):
    c=plane if name!="julia" else .75j
    z=plane.copy() if name=="julia" else np.zeros_like(plane)
    active=np.ones(z.shape,dtype=bool)
    escape=np.zeros(z.shape,dtype=np.int32)
    for k in range(256):
        a=z[active]
        if name=="boat": a=abs(a.real)+1j*abs(a.imag)
        elif name=="negarg": a=-a.real+1j*a.imag
        elif name=="absimag": a=a.real+1j*abs(a.imag)
        elif name=="absreal": a=abs(a.real)+1j*a.imag
        elif name=="argabsreal": a=abs(a.real)-1j*a.imag
        z[active]=a*a+(c[active] if isinstance(c,np.ndarray) else c)
        escaped=active & (np.abs(z)>2)
        escape[escaped]=k+1
        active[escaped]=False
    t=np.log1p(escape)/np.log(257)
    rgb=np.stack([(1-np.cos(t*17))*127.5,(1-np.cos(t*11))*127.5,(1-np.cos(t*23))*127.5],axis=-1).astype(np.uint8)
    rgb[active]=0
    im=Image.fromarray(rgb)
    im.save(out/(name+".png"))
    x,y=i%4*320,i//4*344
    gallery.paste(im.resize((320,320),Image.Resampling.LANCZOS),(x,y))
    draw.text((x+8,y+324),name,fill="white")
gallery.save(preview/"gallery.webp",quality=88)
