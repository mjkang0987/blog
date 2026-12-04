#!/usr/bin/env python3
"""PIKAWORKS Blog OG cards — 1200×630, cream/charcoal/gold.
Legacy --theme dark/yellow aliases retain compatibility with the publishing
pipeline and produce the new cream branding. Use --theme charcoal for dark.
"""
import argparse
import json
import os
from pathlib import Path
import re
import subprocess
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
W, H, MARGIN = 1200, 630, 80
CREAM = {"background": "#FFF9ED", "text": "#38352F", "muted": "#766B5C", "line": "#E8DCC9",
         "accent": "#E6A748", "chip": "#F2B94F", "chip_text": "#38352F"}
CHARCOAL = {"background": "#38352F", "text": "#FFF9ED", "muted": "#D9CDBB", "line": "#665A45",
            "accent": "#F2B94F", "chip": "#F2B94F", "chip_text": "#38352F"}
EMOJI = re.compile("[\U0001F000-\U0001FAFF\U00002600-\U000027BF\U0000FE00-\U0000FE0F]")
def clean(s):
    return re.sub(r"\s+", " ", EMOJI.sub("", str(s))).strip(" -–—·")
def font(size, lang="ko", bold=True):
    nk = 1 if lang=="ko" else 0
    paths = [
      (f"/usr/share/fonts/opentype/noto/NotoSansCJK-{'Bold' if bold else 'Regular'}.ttc",nk),
      ("/System/Library/Fonts/Hiragino Sans GB.ttc",1 if bold else 0) if lang=="ja" else ("/System/Library/Fonts/AppleSDGothicNeo.ttc",6 if bold else 0),
      ("/Library/Fonts/Arial Unicode.ttf",0)]
    for path,index in paths:
        try: return ImageFont.truetype(path,size,index=index)
        except OSError: pass
    raise RuntimeError("A suitable CJK font is required; install Noto Sans CJK.")
def width(d, s, f): return d.textlength(s,font=f)
def wrap(d, s, f, max_w):
    lines=[]; cur=""
    # word-aware for English, character wrapping for CJK.
    tokens=re.findall(r"[A-Za-z0-9]+(?:[.'’%-][A-Za-z0-9]+)*|[ ]|[^A-Za-z0-9 ]",s)
    for token in tokens:
        if cur and width(d,cur+token,f)>max_w:
            lines.append(cur.rstrip());cur=token.lstrip()
        else: cur+=token
    if cur.strip(): lines.append(cur.rstrip())
    return lines
def ellipsis(d,s,f,max_w):
    while s and width(d,s+"…",f)>max_w:s=s[:-1]
    return s.rstrip(" -–—·,")+"…"
def render(title,out,category="",site="blog.pikaworks.kr",theme="cream",logo="",logo_h=45,
           max_chars=42,max_lines=3,lang=None,date="",summary=""):
    out=Path(out); lang=lang or ("ja" if out.stem.endswith("-ja") else "en" if out.stem.endswith("-en") else "ko")
    c=CHARCOAL if theme=="charcoal" else CREAM
    img=Image.new("RGB",(W,H),c["background"]); d=ImageDraw.Draw(img)
    d.rectangle((0,0,W,9),fill=c["accent"])
    logo_path=Path(logo) if logo else ROOT/"assets"/("logo-og-white.png" if theme=="charcoal" else "logo.png")
    mark=Image.open(logo_path).convert("RGBA")
    mark.thumbnail((310,logo_h),Image.Resampling.LANCZOS)
    img.paste(mark,(MARGIN,62),mark)
    date=date or (out.name[:10] if re.match(r"\d{4}-\d{2}-\d{2}",out.name) else "")
    label="BLOG"+("  /  "+date.replace("-",".") if date else "")
    d.text((W-MARGIN,83),label,font=font(23,lang),fill=c["muted"],anchor="rt")
    d.line((MARGIN,138,W-MARGIN,138),fill=c["line"],width=2)
    y=170
    if category:
        cat=clean(category); cf=font(25,lang); cw=min(W-2*MARGIN,int(width(d,cat,cf))+48)
        d.rounded_rectangle((MARGIN,y,MARGIN+cw,y+45),radius=22,fill=c["chip"])
        d.text((MARGIN+cw/2,y+22),cat,font=cf,fill=c["chip_text"],anchor="mm")
        y+=77
    title=clean(title)
    if not title:raise ValueError(f"Empty title: {out}")
    if max_chars>0:
        n=0; cut=len(title)
        for i,ch in enumerate(title):
            n+=1 if ord(ch)>0x2E80 else .5
            if n>max_chars:cut=i;break
        if cut<len(title):
            title=title[:cut].rstrip(" -–—·,")+"…"
    max_lines=max(1,min(3,max_lines)); max_w=W-MARGIN*2
    for size in range(66,35,-2):
        tf=font(size,lang); lines=wrap(d,title,tf,max_w); lh=round(size*1.23)
        if len(lines)<=max_lines and y+len(lines)*lh<=500:break
    if len(lines)>max_lines:
        lines=lines[:max_lines]; lines[-1]=ellipsis(d,lines[-1],tf,max_w)
    for line in lines:
        d.text((MARGIN,y),line,font=tf,fill=c["text"],anchor="lt"); y+=lh
    if summary and y+36<505:
        sf=font(26,lang,False); ss=clean(summary)
        if width(d,ss,sf)>max_w:ss=ellipsis(d,ss,sf,max_w)
        d.text((MARGIN,y+8),ss,font=sf,fill=c["muted"])
    d.line((MARGIN,518,W-MARGIN,518),fill=c["line"],width=2)
    d.text((MARGIN,552),site,font=font(26,lang,False),fill=c["muted"],anchor="lt")
    for x,col in [(1060,"#F2B94F"),(1083,c["accent"]),(1106,c["line"])]:
        d.ellipse((x,549,x+14,563),fill=col)
    out.parent.mkdir(parents=True,exist_ok=True);img.save(out,"PNG",optimize=True)
def all_posts():
    # Jekyll already depends on Ruby; parse the actual YAML frontmatter without new packages.
    ruby='''require "yaml"; require "date"; require "json"
puts JSON.generate(Dir["_posts/*.md"].map{|p| y=YAML.safe_load(File.read(p).split(/^---\\s*$/)[1], [Date,Time], [], true); [p,y["title"],y["image"],y["categories"],y["lang"]]})'''
    # Use a positional-compatible safe_load for macOS Psych and modern keyword API below.
    try: data=json.loads(subprocess.check_output(["ruby","-e",ruby],cwd=ROOT,text=True,stderr=subprocess.DEVNULL))
    except subprocess.CalledProcessError:
        ruby=ruby.replace("[Date,Time], [], true","permitted_classes: [Date,Time], aliases: true")
        data=json.loads(subprocess.check_output(["ruby","-e",ruby],cwd=ROOT,text=True))
    seen=set()
    for post,title,image,cats,lang in data:
        if not image or not image.startswith("/assets/og/"):raise ValueError(f"Unexpected OG path: {post}: {image}")
        out=ROOT/image.lstrip("/")
        if out in seen:raise ValueError(f"Duplicate image path: {image}")
        seen.add(out)
        cat=cats[0] if isinstance(cats,list) and cats else (cats or "")
        render(title,out,cat,lang="en" if lang=="en-US" else lang)
    print(f"Regenerated {len(seen)} post images.")
def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--title");ap.add_argument("--out");ap.add_argument("--all",action="store_true")
    ap.add_argument("--category",default="");ap.add_argument("--site",default="blog.pikaworks.kr")
    ap.add_argument("--theme",default="cream",choices=["cream","charcoal","dark","yellow"])
    ap.add_argument("--chip-bolt",action="store_true",help="Legacy compatibility; new cards use wordmark.")
    ap.add_argument("--logo",default="");ap.add_argument("--logo-h",type=int,default=45)
    ap.add_argument("--max-chars",type=float,default=42);ap.add_argument("--max-lines",type=int,default=3)
    ap.add_argument("--lang",choices=["ko","en","ja"]);ap.add_argument("--date",default="");ap.add_argument("--summary",default="")
    a=ap.parse_args()
    if a.all:all_posts();return
    if not a.title or not a.out:ap.error("--title and --out, or --all, are required")
    render(a.title,a.out,a.category,a.site,a.theme,a.logo,a.logo_h,a.max_chars,a.max_lines,a.lang,a.date,a.summary)
    print("saved:",a.out)
if __name__=="__main__":main()
