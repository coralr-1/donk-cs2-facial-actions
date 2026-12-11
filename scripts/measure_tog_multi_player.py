"""Measure optical motion from private EWC side-camera crops; no pixels are exported."""
import argparse
import json
from pathlib import Path
import cv2 as cv
import numpy as np

def load(d,name):
    return [json.loads(s) for s in (d/(name+".jsonl")).read_text().splitlines()]

# Camera positions differ by map. Centers are fixed within a map/player.
# Local coordinates refer to the top-left of each stored 96 x 72 crop.
SPIRIT = ("tN1R","donk","magixx","zont1x","sh1ro")
VITALITY = {"ropz":(29,29),"ZywOo":(49,33),"apEX":(63,34),"flameZ":(54,34),"mezii":(45,34)}
CENTER = {
    "A": [(50,27),(44,24),(49,28),(30,36),(38,29)],
    "B": [(34,30),(38,24),(58,29),(49,29),(44,29)],
    "C": [(42,30),(47,26),(51,25),(43,27),(49,29)],
    "D": [(34,29),(48,24),(37,27),(63,31),(49,31)],
    "E": [(32,28),(53,28),(52,38),(46,33),(40,32)],
    "F": [(40,30),(44,30),(51,34),(68,36),(63,26)],
    "G": [(47,30),(44,28),(57,29),(55,32),(48,29)],
    "H": [(49,30),(47,30),(47,23),(73,31),(49,26)],
    "I": [(53,27),(70,31),(52,31),(49,29),(67,32)],
    "J": [(54,28),(52,30),(51,26),(60,35),(51,27)],
    "K": [(57,27),(47,28),(43,28),(61,28),(47,24)],
    "L": [(61,36),(57,28),(47,27),(66,31),(45,38)],
    "M": [(47,31),(57,29),(63,33),(47,33),(51,30)],
    "N": [(44,27),(60,29),(47,34),(63,28),(55,29)],
    "O": [(45,26),(52,28),(56,31),(66,29),(50,26)],
}

def norm(x):
    v=x.astype(np.float32)
    return (v-v.mean())/max(v.std(),8)

def feature(a,b,cx,cy):
    x0=max(2,cx-18); x1=min(94,cx+18); y0=max(5,cy-17); y1=min(66,cy+18)
    A=a[y0:y1,x0:x1];B=b[y0:y1,x0:x1]
    roi = np.zeros_like(a);roi[y0:y1,x0:x1]=1
    bgA,bgB=a[roi==0],b[roi==0]
    na,nb=norm(A),norm(B)
    # Subtract overall offset and contrast changes inside the region of interest.
    diff=float(np.abs(na-nb).mean())
    dy=min(24,max(12,cy-y0+5))
    lower=float(np.abs(norm(A[dy:])-norm(B[dy:])).mean())
    # Use forward/backward point tracking. Positive motion is in source-camera pixels.
    eh=3
    Aa=np.uint8(np.clip(na*42+128,0,255));Bb=np.uint8(np.clip(nb*42+128,0,255))
    pts=cv.goodFeaturesToTrack(Aa,maxCorners=35,qualityLevel=.03,minDistance=3,blockSize=3)
    mag=net=0.; quality=0
    if pts is not None:
        p,s,_=cv.calcOpticalFlowPyrLK(Aa,Bb,pts,None,winSize=(13,13),maxLevel=1)
        if p is not None:
            e,t,_=cv.calcOpticalFlowPyrLK(Bb,Aa,p,None,winSize=(13,13),maxLevel=1)
            if e is not None:
                ok=(s[:,0]>0)&(t[:,0]>0)&(np.linalg.norm((pts-e)[:,0,:],axis=1)<1.5)
                quality=int(ok.sum())
                if quality>=eh:
                    delta=(p-pts)[ok,0,:]
                    mag=float(np.median(np.linalg.norm(delta,axis=1)))
                    net=float(np.linalg.norm(np.median(delta,axis=0)))
    features={
        "base_mean":float(bgA.mean()/255),"delta_mean":float(abs(bgA.mean()-bgB.mean())/255),
        "base_contrast":float(bgA.std()/255),"delta_contrast":float(abs(bgA.std()-bgB.std())/255),
        "background_diff":float(np.abs(norm(bgA)-norm(bgB)).mean()),
        "roi_mad":diff,"lower_roi_mad":lower,
        "flow":mag,"net_flow":net,"flow_points":quality
    }
    return {k:round(v,7) for k,v in features.items()}

def main():
    args=argparse.ArgumentParser()
    args.add_argument("experiment",type=Path)
    opt=args.parse_args()
    d=opt.experiment
    cv.setNumThreads(1)
    f={(r["key"],r["n"]):r for r in load(d,"source_frames")}
    seq=load(d,"sequences")
    roster={r["id"]:r["player"] for r in load(d,"candidates")}
    z={}
    with (d/"motion_features.jsonl").open("w") as out:
        for q in seq:
            key=q["key"];source=d/"private"/"stage"/key
            if key not in z: z={key:(json.loads((source/"data.json").read_text()),np.load(source/"faces.npy"))}
            h,pix=z[key];lookup={n:i for i,n in enumerate(h["ids"])}
            player=roster[q["id"]];ix=h["roster"].index(player)
            cx,cy=CENTER[key[0]][SPIRIT.index(player)] if player in SPIRIT else VITALITY[player]
            def line(tag,k,n,m):
                x=f[key,n]["time_s"];y=f[key,m]["time_s"]
                im,jm=pix[lookup[n],ix],pix[lookup[m],ix]
                v={"id":q["id"],"key":key,"window":tag,"type":k,"a":n,"b":m,
                   "duration_s":round(y-x,6),"relative_post_s":round(y-f[key,q["main"][4]]["time_s"],6),
                   **feature(im,jm,cx,cy)}
                out.write(json.dumps(v,separators=(',',':'))+"\n")
            a,b=q["main"][4:6]
            line("nearest","event",a,b)
            for tag,(end,control) in q["windows"].items():
                line(tag,"event",a,end)
                if control:line(tag,"control",*control)
if __name__=="__main__":
    main()
