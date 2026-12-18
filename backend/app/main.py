import json,os,re
from pathlib import Path
from fastapi import FastAPI,HTTPException,UploadFile,File
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from PyPDF2 import PdfReader
from docx import Document
import requests

app=FastAPI(title="HackPath AI API",version="1.0.0")
app.add_middleware(CORSMiddleware,allow_origins=["http://localhost:5173"]+[o for o in os.getenv("CORS_ORIGINS","").split(",") if o],allow_origin_regex=r"https://hackpath[a-z0-9-]*\.vercel\.app",allow_methods=["*"],allow_headers=["*"])
CATALOGUE=json.loads((Path(__file__).parent/"data/sih2026.json").read_text())
SKILLS=["python","react","fastapi","javascript","typescript","node","postgresql","sql","machine learning","deep learning","computer vision","nlp","llm","tensorflow","pytorch","iot","embedded","fpga","vlsi","arduino","raspberry pi","gis","cybersecurity","blockchain","figma","docker"]

def match(problem,members,hours):
 d=problem; profile=" ".join(" ".join(m.get("skills",[])+m.get("interests",[])+[m.get("role","")]).lower() for m in members)
 required=d.get("requiredSkills",[]);covered=[x for x in required if x.lower() in profile];missing=[x for x in required if x.lower() not in profile]
 skill=round(len(covered)/max(1,len(required))*100); feasibility=max(10,100-d.get("difficulty",3)*12-(25 if d.get("hardwareDependency")=="High" and hours<48 else 0)); beginner=20 if any(m.get("level")=="Beginner" for m in members) else 10
 score=round(skill*.52+feasibility*.33+beginner*.15)
 return {"id":d["id"],"title":d["title"],"theme":d["theme"],"organization":d["organization"],"track":d["track"],"score":score,"skillScore":skill,"feasibility":feasibility,"covered":covered,"gaps":missing,"payload":d}

@app.get("/")
def root():
    return {"service": "HackPath AI API", "status": "ok", "health": "/api/health", "docs": "/docs"}

@app.get("/api/health")
def health(): return {"ok":True,"catalogue":len(CATALOGUE),"software":172,"hardware":54}
@app.get("/api/problem-statements")
def statements(q:str="",track:str="",theme:str=""):
 q=q.lower();return [x for x in CATALOGUE if(not q or q in (x["id"]+x["title"]+x["theme"]+x["organization"]).lower())and(not track or x["track"].lower()==track.lower())and(not theme or x["theme"].lower()==theme.lower())]
@app.get("/api/problem-statements/{ps_id}")
def statement(ps_id:str):
 x=next((x for x in CATALOGUE if x["id"]==ps_id),None)
 if not x:raise HTTPException(404,"PS not found")
 return x
@app.post("/api/recommendations")
def recommendations(body:dict):
 members=body.get("members",[]);hours=int(body.get("hoursLeft",36)); ranked=sorted([match(x,members,hours) for x in CATALOGUE],key=lambda x:x["score"],reverse=True)
 return {"meta":{"analysed":len(ranked),"members":len(members),"hoursLeft":hours},"results":ranked}
@app.post("/api/profile/resume")
async def resume(file:UploadFile=File(...)):
 raw=await file.read();tmp=Path("/tmp")/file.filename;tmp.write_bytes(raw)
 if tmp.suffix.lower()==".pdf":text="\n".join(p.extract_text()or""for p in PdfReader(str(tmp)).pages)
 elif tmp.suffix.lower()==".docx":text="\n".join(p.text for p in Document(str(tmp)).paragraphs)
 else:text=raw.decode(errors="ignore")
 low=text.lower();return {"skills":[s for s in SKILLS if s in low],"preview":text[:600]}
@app.post("/api/profile/github")
def github(body:dict):
 m=re.search(r"github\.com/([^/]+)",body.get("url","")or"")
 if not m:raise HTTPException(400,"Enter a GitHub profile URL")
 h={"Accept":"application/vnd.github+json"};token=os.getenv("GITHUB_TOKEN");
 if token:h["Authorization"]=f"Bearer {token}"
 r=requests.get(f"https://api.github.com/users/{m.group(1)}/repos?per_page=100",headers=h,timeout=12);repos=r.json()
 if not isinstance(repos,list):raise HTTPException(502,"GitHub profile could not be analysed")
 langs=sorted({x.get("language").lower() for x in repos if x.get("language")});return {"username":m.group(1),"skills":langs,"repositories":[{"name":x.get("name"),"language":x.get("language"),"url":x.get("html_url")}for x in repos[:12]]}
