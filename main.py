import sys,re
from pathlib import Path
def audit(f):
 err=[];pending=False;count=0
 for n,l in enumerate(f.read_text(encoding="utf-8-sig").splitlines(),1):
  s=l.strip()
  if not s or s=="#EXTM3U":continue
  if s.startswith("#EXTINF:"):
   if pending:err.append(f"{n}: previous EXTINF has no media")
   pending=True
   if "," not in s:err.append(f"{n}: malformed EXTINF")
  elif s.startswith("#"):continue
  else:
   count+=1
   if not re.match(r"^[a-z]+://",s,re.I) and not(f.parent/s).is_file():err.append(f"{n}: missing {s}")
   pending=False
 if pending:err.append("last EXTINF has no media")
 return count,err
if __name__=="__main__":
 try:n,e=audit(Path(sys.argv[1]));print("Entries:",n);print("\n".join(e) if e else "Playlist valid.")
 except Exception as x:print(x);raise SystemExit(2)
 raise SystemExit(bool(e))