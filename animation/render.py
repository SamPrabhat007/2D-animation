#!/usr/bin/env python3
"""Render a 60-second 2D village cartoon MP4 using SVG scenes + FFmpeg.

Requirements: Python 3.10+, Pillow, cairosvg, imageio-ffmpeg.
Run: python render.py
Output: output/ramu-village-story.mp4
"""
from pathlib import Path
import math, subprocess, shutil
from PIL import Image, ImageDraw, ImageFont
import cairosvg
import imageio_ffmpeg

W,H,FPS=1280,720,24
OUT=Path("output"); FRAMES=OUT/"frames"; OUT.mkdir(exist_ok=True); FRAMES.mkdir(exist_ok=True)
FONT_CANDIDATES=["/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf","/usr/share/fonts/truetype/noto/NotoSansDevanagari-Regular.ttf"]
FONT_BOLD_CANDIDATES=["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf","/usr/share/fonts/truetype/noto/NotoSansDevanagari-Bold.ttf"]
def font(size,bold=False):
    for p in (FONT_BOLD_CANDIDATES if bold else FONT_CANDIDATES):
        if Path(p).exists(): return ImageFont.truetype(p,size)
    return ImageFont.load_default()
def scene_svg(i,t):
    # Six coherent shots. Ramu and Grandma keep the same clothing/design.
    sky='<defs><linearGradient id="sky" x2="0" y2="1"><stop stop-color="#75cce6"/><stop offset="1" stop-color="#f5e9ba"/></linearGradient></defs><rect width="1280" height="720" fill="url(#sky)"/>'
    sun=f'<circle cx="{1050-30*math.sin(t/10)}" cy="110" r="58" fill="#ffd76b"/>'
    hills='<path d="M0 410 Q180 280 390 390 T800 360 T1280 390 V720 H0Z" fill="#9ac57a"/><rect y="475" width="1280" height="245" fill="#68a85b"/>'
    clouds=''.join(f'<g fill="white" opacity=".85" transform="translate({(x+25*t)%1450-120},0)"><ellipse cx="0" cy="150" rx="56" ry="22"/><circle cx="-25" cy="140" r="26"/><circle cx="12" cy="132" r="30"/><circle cx="42" cy="147" r="24"/></g>' for x in (80,510,950))
    huts='<g><path d="M50 440 L180 320 L310 440Z" fill="#a95f37"/><rect x="75" y="440" width="210" height="155" fill="#e8bd7c"/><rect x="155" y="500" width="58" height="95" fill="#75452e"/><path d="M880 430 L1000 320 L1120 430Z" fill="#a95f37"/><rect x="900" y="430" width="200" height="165" fill="#edc889"/><rect x="970" y="495" width="55" height="100" fill="#75452e"/></g>'
    tree='<path d="M625 500 Q650 360 625 250 L675 250 Q655 370 690 500Z" fill="#80502d"/><g fill="#397e43"><circle cx="650" cy="240" r="120"/><circle cx="555" cy="285" r="78"/><circle cx="745" cy="290" r="82"/><circle cx="650" cy="160" r="75"/></g>'
    fruit=''.join(f'<ellipse cx="{x}" cy="{y+4*math.sin(t*2+j)}" rx="13" ry="20" fill="#f6b72e"/>' for j,(x,y) in enumerate([(585,280),(710,225),(655,340),(750,305)]))
    path='<path d="M420 720 Q530 560 680 550 Q820 550 920 720Z" fill="#d9b77c"/>'
    # Ramu's pose/movement changes with the action.
    x=400 if i<2 else (430 if i==2 else 440)
    jump=0
    if i==1: jump=35*abs(math.sin(t*math.pi/5))
    if i==2: jump=-12*math.sin(t*math.pi/2)
    ramu=f'''<g transform="translate({x} {490-jump})">
      <circle cx="0" cy="-72" r="34" fill="#9b5c37"/><path d="M-33 -82 Q-24 -122 15 -110 Q38 -98 31 -76Z" fill="#30251e"/>
      <circle cx="-11" cy="-76" r="4" fill="#201b19"/><circle cx="12" cy="-76" r="4" fill="#201b19"/>
      <path d="M-9 -59 Q0 -52 10 -60" stroke="#6b2720" stroke-width="4" fill="none"/>
      <path d="M-31 -35 Q0 -55 31 -35 L38 95 L-38 95Z" fill="#e35e3e"/>
      <path d="M-27 -15 L-58 28 M28 -12 L55 20" stroke="#9b5c37" stroke-width="17" stroke-linecap="round"/>
      <path d="M-22 95 L-30 170 M22 95 L30 170" stroke="#4a3c32" stroke-width="19" stroke-linecap="round"/>
      <path d="M-48 171h34 M15 171h34" stroke="#35271f" stroke-width="13" stroke-linecap="round"/>
    </g>'''
    grandma='''<g transform="translate(830 505)"><circle cx="0" cy="-80" r="34" fill="#9b6549"/><path d="M-34 -91 Q-28 -132 8 -125 Q35 -119 35 -89 L25 -105 L-25 -105Z" fill="#eee4cf"/><path d="M-38 -40 Q0 -60 38 -40 L52 105 L-52 105Z" fill="#8c6eb0"/><path d="M-25 -10 L-65 25 M25 -10 L65 25" stroke="#9b6549" stroke-width="17" stroke-linecap="round"/><path d="M-12 -85h5 M12 -85h5" stroke="#29201c" stroke-width="5"/><path d="M-9 -65 Q0 -58 9 -65" stroke="#6b2720" stroke-width="3" fill="none"/></g>'''
    stick=''
    if i>=3: stick=f'<path d="M{480+10*math.sin(t*2)} 510 L{720+10*math.sin(t*2)} 205" stroke="#a87943" stroke-width="13" stroke-linecap="round"/>'
    mango_drop=''
    if i==4:
        y=min(520,260+240*(t/10)**2)
        mango_drop=f'<ellipse cx="720" cy="{y}" rx="15" ry="22" fill="#f6b72e"/>'
    basket='<path d="M740 575h100l-14 75h-72z" fill="#b8793e" stroke="#714522" stroke-width="6"/><path d="M752 575q38 -55 76 0" fill="none" stroke="#714522" stroke-width="6"/>'
    goat='<g transform="translate(1080 550)"><ellipse cx="0" cy="0" rx="42" ry="26" fill="#f7f0dc"/><circle cx="35" cy="-22" r="20" fill="#f7f0dc"/><path d="M25 -39l-10 -20 M46 -39l12 -20" stroke="#75543a" stroke-width="6"/><path d="M-25 20v35 M12 20v35" stroke="#59422e" stroke-width="8"/><circle cx="42" cy="-25" r="3" fill="#222"/></g>'
    birds='<path d="M340 185q15 -18 30 0q15 -18 30 0 M900 210q12 -15 24 0q12 -15 24 0" fill="none" stroke="#354d3e" stroke-width="5"/>'
    # In final shot the fruit is shared: three fruit shapes appear near them.
    shared=''
    if i==5:
        shared=''.join(f'<ellipse cx="{x}" cy="{y}" rx="16" ry="23" fill="#f6b72e"/>' for x,y in [(720,550),(780,555),(850,555)])
    # Mild parallax by moving clouds, plus gentle tree sway.
    return sky+sun+clouds+hills+huts+path+tree+f'<g transform="rotate({2*math.sin(t/2)} 650 250)">{fruit}</g>'+goat+birds+ramu+grandma+stick+basket+mango_drop+shared
def make_frame(i,t):
    svg=scene_svg(i,t)
    png=cairosvg.svg2png(bytestring=svg.encode(),output_width=W,output_height=H)
    import io
    im=Image.open(io.BytesIO(png)).convert("RGB")
    # Story captions as a lower-third.
    captions=[
      "एक छोटे से गाँव में रहता था रामू। उसे आम बहुत पसंद थे।",
      "एक सुबह उसने पेड़ पर लटका सबसे मीठा आम देखा।",
      "रामू उछला… लेकिन आम हाथ नहीं आया! धप्प!",
      "दादी बोलीं— बेटा, समझदारी से काम लो।",
      "रामू ने बाँस की छड़ी से आम नीचे गिरा दिया।",
      "रामू ने आम दादी के साथ बाँटा। खुशी सबमें बाँट गई!"
    ]
    d=ImageDraw.Draw(im)
    d.rounded_rectangle((55,610,1225,690),radius=24,fill=(20,35,29))
    txt=captions[i]
    f=font(32,True)
    box=d.textbbox((0,0),txt,font=f)
    d.text(((W-(box[2]-box[0]))/2,628),txt,font=f,fill="white",stroke_width=0)
    return im
def main():
    ffmpeg=imageio_ffmpeg.get_ffmpeg_exe()
    audio=OUT/"village_ambience.wav"
    import wave, struct
    # Original soft flute-like synthesized ambience + bird chirps, no external assets.
    sr=44100
    with wave.open(str(audio),"w") as wav:
        wav.setnchannels(1); wav.setsampwidth(2); wav.setframerate(sr)
        for n in range(sr*60):
            t=n/sr
            fade=min(1,t/2,(60-t)/2)
            melody=(0.055*math.sin(2*math.pi*(261.63 if int(t*2)%8<2 else 293.66 if int(t*2)%8<4 else 329.63 if int(t*2)%8<6 else 392.00)*t))
            birds=0.012*math.sin(2*math.pi*1750*t)*max(0,math.sin(2*math.pi*.22*t))**10
            sample=max(-1,min(1,(melody+birds)*fade))
            wav.writeframesraw(struct.pack("<h",int(sample*32767)))
    idx=0
    for s in range(6):
        for k in range(FPS*10):
            frame=make_frame(s,k/FPS)
            frame.save(FRAMES/f"{idx:05d}.jpg",quality=90)
            idx+=1
    output=OUT/"ramu-village-story.mp4"
    cmd=[ffmpeg,"-y","-framerate",str(FPS),"-i",str(FRAMES/"%05d.jpg"),"-i",str(audio),
         "-c:v","libx264","-pix_fmt","yuv420p","-r",str(FPS),"-c:a","aac","-b:a","128k",
         "-shortest","-movflags","+faststart",str(output)]
    subprocess.run(cmd,check=True)
    print(f"Created {output}")
if __name__=="__main__": main()
