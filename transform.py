#!/usr/bin/env python3
"""Rhythm Heaven Groove companion adaptation: official 1.0.0 (1240x1080 Thor)
-> default canvas 1280x960 (4:3 Lite+), canvas_alt 1240x1080 narrow (Thor).
Original rects become rect_alt; scaled rects are default. x_scale/y_scale
scaled by same factors (dynamic timing-dot offsets are in canvas pixels).
English UI unchanged, no native module in official package."""
import json, zipfile, os, hashlib
SRC="/opt/peanuts-work/rhythm-src/official/0100D9F01D474000-RhythmHeavenGroove-1.0.0.dsmod.zip"
OUT="/opt/peanuts-work/rhythm-src/dist/0100D9F01D474000-RhythmHeavenGroove-1.0.1.dsmod.zip"
SX,SY=1280/1240,960/1080
def sx(v): return int(round(v*SX))
def sy(v): return int(round(v*SY))
zin=zipfile.ZipFile(SRC)
m=json.loads(zin.read("dualscreen/manifest.json"))
assert (m["canvas_w"],m["canvas_h"])==(1240,1080), (m["canvas_w"],m["canvas_h"])
n=0
def walk(o):
    global n
    if isinstance(o,dict):
        if isinstance(o.get("rect"),list) and len(o["rect"])==4:
            x,y,w,h=o["rect"]
            o["rect_alt"]=[x,y,w,h]
            o["rect"]=[sx(x),sy(y),sx(w) if w else 0,sy(h) if h else 0]
            n+=1
        if isinstance(o.get("wrap_width"),(int,float)):
            o["wrap_width_alt"]=o["wrap_width"]; o["wrap_width"]=sx(o["wrap_width"])
        if isinstance(o.get("x_scale"),(int,float)): o["x_scale"]=round(o["x_scale"]*SX,6)
        if isinstance(o.get("y_scale"),(int,float)): o["y_scale"]=round(o["y_scale"]*SY,6)
        for v in o.values(): walk(v)
    elif isinstance(o,list):
        for v in o: walk(v)
walk(m)
m["canvas_w"]=1280; m["canvas_h"]=960; m["min_runtime"]=25
final={}
for k,v in m.items():
    final[k]=v
    if k=="canvas_h": final["canvas_alt"]={"w":1240,"h":1080,"when":"narrow"}
manifest=json.dumps(final,ensure_ascii=False,separators=(",",":")).encode()
p=json.loads(zin.read("package.json")); p["version"]="1.0.1"; p["min_runtime"]=25
package=(json.dumps(p,indent=1)+"\n").encode()
os.makedirs(os.path.dirname(OUT),exist_ok=True)
with zipfile.ZipFile(OUT,"w",zipfile.ZIP_DEFLATED) as zout:
    for info in zin.infolist():
        data=zin.read(info.filename)
        if info.filename=="dualscreen/manifest.json": data=manifest
        elif info.filename=="package.json": data=package
        zi=zipfile.ZipInfo(info.filename,date_time=(1980,1,1,0,0,0))
        zi.compress_type=zipfile.ZIP_DEFLATED; zi.external_attr=info.external_attr
        zout.writestr(zi,data)
print("rects",n,"out",OUT,os.path.getsize(OUT),hashlib.sha256(open(OUT,"rb").read()).hexdigest())
