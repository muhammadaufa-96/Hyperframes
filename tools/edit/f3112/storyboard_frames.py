import sys,re,json,subprocess
sys.path.insert(0,"/home/user/Hyperframes/tools/edit/f1112d")
import kit1112 as k, gen
from kit1112 import V12,ICON
R="/home/user/Hyperframes/f3112/"
def cap(c,txt,hot=(),css=""):
    s="".join(f'<span class="w{" hot" if re.sub(r"[^\w-]","",w).lower() in hot else ""}">{w}</span>' for w in txt.split())
    c.layers.append(f'<div class="cv" style="{css}"><div class="cv-p">{s}</div></div>')
def m(name,img,fn,extra=""):
    c=V12("x",10); c.layers.clear(); fn(c)
    h="".join(l for l in c.layers if "<audio" not in l).replace('style="opacity:0"','')
    open(R+f"m_{name}.html","w").write(f"<meta charset=utf-8><style>{gen.CSS}\nbody{{margin:0;width:1080px;height:1920px;overflow:hidden;position:relative;font-family:Montserrat;color:#fff;background:#000}}.bg{{position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover}}section{{position:absolute;inset:0}}{extra}</style><img class=bg src='gr/{img}.jpg'>{h}")
    return name
L=[]
def a(*x,**y): L.append(m(*x,**y))
Q=("✓","")

def F(name,img,cap_,hot,*ops):
    def f(c):
        for o in ops: o(c)
        cap(c,cap_,hot)
    a(name,img,f)
tag=lambda t,i,s="": (lambda c:c.mtag(t,0,3,icon=i,top=330,**({"small":s} if s else {})))

two=lambda *f:(lambda c:[x(c) for x in f])
F("s1","8542_12","Aku pun tak sangka",("sangka",),lambda c:c.hook21("Tak sangka apa aku dah harungi","2026","DAH HABIS",0,3,icon="star",sub="Tahun transisi untuk aku"))
F("s3","8542_22","Alhamdulillah.",("alhamdulillah",),lambda c:c.stamp2("Alhamdulillah",0,2,top=330,cls="y"))
F("s4","8542_30.2","memberi manfaat kepada orang lain",("manfaat",),tag("Lebih bagi manfaat","heart","2027"))
F("s6","8542_52.4","kita tengah buat kaunter",("kaunter",),lambda c:c.pin2("Perak","Kaunter klinik",0,3,top=330))
F("s7","8542_68","custom meja bentuk bulat",("custom","meja","bulat"),lambda c:c.pin2("Seri Permaisuri","Meja makan custom",0,3,top=330))
F("s8","8542_89","sinki untuk projek klinik",("sinki","klinik"),lambda c:c.pin2("Perak","Sinki klinik",0,3,top=330))
F("s10","8542_124.6","korang terus maju ke hadapan",("maju",),tag("Azam 2027 tercapai","check","Doa aku"))
F("s11","8542_124.4","aku pun boleh terus sukses",("sukses",),tag("Doakan aku dan tim","heart"))
F("s12","8542_142.6","See you in 2027",("2027",),lambda c:c.stamp2("Jumpa tahun depan",0,2,top=330,cls="y"))
open(R+"shot.cjs","w").write("""const{chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
for(const n of %s){await p.goto('file://%sm_'+n+'.html');await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:'%smk_'+n+'.png'})}await b.close()})()"""%(json.dumps(L),R,R))
subprocess.run(["node",R+"shot.cjs"],check=True)
