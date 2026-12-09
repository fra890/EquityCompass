"""Regenerate the hero depth layers with Google image models (Nano Banana).
Usage: GOOGLE_AI_STUDIO_KEY=... python3 generate_hero_layers.py   (run from tidemark-site/tools; needs Pillow, numpy)
Step 1 makes the scene, step 2 isolates each depth plane on magenta, step 3 keys it to transparency."""
import os,json,base64,urllib.request,concurrent.futures as cf
def gen(prompt,out,refs=(),model='gemini-nano-banana-3',aspect='16:9',size='2K'):
    parts=[]
    for r in refs:
        parts.append({'inlineData':{'mimeType':'image/png' if r.endswith('png') else 'image/jpeg','data':base64.b64encode(open(r,'rb').read()).decode()}})
    parts.append({'text':prompt})
    body={'contents':[{'parts':parts}],'generationConfig':{'responseModalities':['IMAGE'],'imageConfig':{'aspectRatio':aspect,'imageSize':size}}}
    req=urllib.request.Request(f'https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent',data=json.dumps(body).encode(),headers={'x-goog-api-key':os.environ['GOOGLE_AI_STUDIO_KEY'],'Content-Type':'application/json'})
    try:
        d=json.load(urllib.request.urlopen(req,timeout=300))
    except urllib.error.HTTPError as e:
        print('ERR',e.code,e.read()[:800]);return False
    for c in d.get('candidates',[]):
        for p in c.get('content',{}).get('parts',[]):
            if 'inlineData' in p:
                open(out,'wb').write(base64.b64decode(p['inlineData']['data']));print('ok',out,p['inlineData']['mimeType']);return True
    print('noimg',json.dumps(d)[:800]);return False
os.makedirs('img',exist_ok=True)
gen(**{'out': 'img/scene.png', 'prompt': 'Cinematic wide landscape photograph, pre-dawn blue hour on the Southern California coast near La Jolla. Composition in four clearly separated depth planes for a parallax website hero: (1) a large calm sky filling the top 55% of the frame, deep navy at the top fading to a pale warm ivory glow at the horizon, a few thin high clouds; (2) a distant low headland in soft haze on the right at the horizon with a flat calm Pacific ocean; (3) a mid-ground sandstone bluff rising on the left third, with a few wind-shaped Torrey pines on top, silhouetted dark navy; (4) dark wet foreground rocks and smooth wet sand across the whole bottom 22% of the frame, with one crisp pale foam line where the tide has just receded. Palette restricted to deep navy #0C2033, tide blue #0B668F, slate, and pale ivory. Still, quiet, expensive, editorial, like a private bank brochure. Large empty sky area in the centre and right for a headline. No people, no boats, no buildings, no text, no logos, no birds. Shot on medium format, 35mm lens, very fine detail, natural film grain.'})
S='img/scene.png'
K="Keep every kept pixel exactly identical to the input: same position, same scale, same framing, same colours, same lighting. Do not move, redraw, restyle or crop anything."
jobs=[
 dict(out='img/L0_back.png',refs=[S],prompt="Edit this photo: remove the sandstone bluff, the trees, all rocks and the sandy beach completely. Replace them with a natural continuation of the open sky down to the horizon line and the calm open ocean filling everything below the horizon all the way to the bottom and left edges, with gentle ripples. Keep the distant hazy headland on the horizon, the sky, the clouds and the existing ocean unchanged. Same framing and horizon height. No text."),
 dict(out='img/L1_bluff.png',refs=[S],prompt="Layer isolation for compositing. Keep ONLY the sandstone bluff on the left together with the trees and vegetation growing on top of it (down to where the cliff base meets the dark flat rocks). Replace everything else, including the sky, ocean, distant headland, flat tidal rocks and sand, with a perfectly flat solid pure magenta #FF00FF background, with a clean sharp edge around the bluff and around every tree branch. "+K),
 dict(out='img/L2_fore.png',refs=[S],prompt="Layer isolation for compositing. Keep ONLY the foreground: the dark flat tidal rocks in the lower part of the frame, the wet sand beach, and the thin white foam line of the shoreline with the shallow water directly touching the sand. Replace everything else, including the sky, the open ocean, the distant headland, the tall sandstone bluff and its trees, with a perfectly flat solid pure magenta #FF00FF background with a clean sharp edge. "+K),
 dict(out='img/tideline.png',prompt="Overhead aerial photograph looking straight down at a quiet beach at blue hour: dark wet navy sand on the lower left, deep blue-teal calm water on the upper right, and between them one long, thin, delicate pale foam line curving diagonally across the frame where the tide has just receded, with two fainter older tide lines left behind on the sand. Minimal, abstract, very dark and low-contrast overall, palette deep navy #0C2033 and tide blue #0B668F with pale ivory foam. No people, no footprints, no objects, no text. Fine detail, subtle film grain, editorial."),
]
with cf.ThreadPoolExecutor(4) as ex: list(ex.map(lambda j: gen(**j),jobs))
from PIL import Image, ImageFilter, ImageOps
import numpy as np
OUT='../img/'
W=2400
def key(src,dst):
    im=Image.open(src).convert('RGB'); a=np.asarray(im).astype(np.float32)
    R,G,B=a[...,0],a[...,1],a[...,2]
    m=np.minimum(R,B)-G
    al=1-np.clip((m-50)/(150-50),0,1)
    al_img=Image.fromarray((al*255).astype(np.uint8)).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(0.8))
    al=np.asarray(al_img).astype(np.float32)/255
    s=np.clip(m,0,None)          # despill: pull R and B down toward G
    a[...,0]=R-s*np.clip((R-G)/(np.maximum(m,1)),0,1)*1.0
    a[...,2]=B-s*np.clip((B-G)/(np.maximum(m,1)),0,1)*1.0
    out=np.dstack([np.clip(a,0,255),al*255]).astype(np.uint8)
    o=ImageOps.mirror(Image.fromarray(out,'RGBA')); o=o.resize((W,int(W*o.size[1]/o.size[0])),Image.LANCZOS)
    o.save(OUT+dst,quality=86,method=6); return o
back=ImageOps.mirror(Image.open('img/L0_back.png').convert('RGB')); back=back.resize((W,int(W*back.size[1]/back.size[0])),Image.LANCZOS)
back.save(OUT+'hero-back.jpg',quality=84,progressive=True)
bl=key('img/L1_bluff.png','hero-bluff.webp'); fo=key('img/L2_fore.png','hero-fore.webp')
t=Image.open('img/tideline.png').convert('RGB'); t=t.resize((2000,int(2000*t.size[1]/t.size[0])),Image.LANCZOS); t.save(OUT+'tideline.jpg',quality=82,progressive=True)
