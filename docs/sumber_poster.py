from PIL import Image
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A3
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from fontTools.ttLib import TTFont as F
from fontTools.varLib.instancer import instantiateVariableFont as I
for n,w in (('R',400),('B',700)): I(F('dm.ttf'),{'wght':w,'opsz':24}).save(n+'.ttf'); pdfmetrics.registerFont(TTFont(n,n+'.ttf'))
pdfmetrics.registerFont(TTFont('A','anton.ttf'))
src=Image.open('/mnt/user-data/uploads/1798777579141_Poster.jpg').convert('RGB')
W,H=A3; c=canvas.Canvas('/mnt/user-data/outputs/Poster_Kelompok3.pdf',pagesize=A3)
G,BR,CR,TX='#2E6B45','#5A3825','#F4EDDC','#3A2418'
c.setFillColor(CR); c.rect(0,0,W,H,fill=1,stroke=0)
c.saveState(); p=c.beginPath(); p.rect(0,H-262,W,262); c.clipPath(p,stroke=0)
from reportlab.lib.colors import HexColor as X
c.linearGradient(0,H,0,H-262,(X(BR),X(G))); c.restoreState()
def t(x,y,s,f='R',z=24,col=TX,max_w=None):
    w=pdfmetrics.stringWidth(s,f,z)
    assert x+w<=(max_w or W-20),(s,x+w)
    c.setFillColor(col); c.setFont(f,z); c.drawString(x,y,s)
def img(box,x,y,s): c.drawImage(ImageReader(src.crop(box)),x,y,s,s)
def head(x,y,s,col=G): t(x,y,s,'A',30,col)
def rule(y): c.setStrokeColor('#D5C5A8'); c.line(30,y,W-30,y)
t(30,H-80,'Memilah Keluhan Pembeli','A',72,CR); t(30,H-164,'Tokopedia Secara Otomatis','A',72,CR)
t(30,H-196,'Elvy Nur Khasanah (60200124163) · Salmia (60200124113)','B',24,CR)
t(30,H-224,'Anisa Rihlah Rahmania (60200124007)','B',24,CR)
t(30,H-252,'Pemelajaran Mesin 2026/2027 · Dosen: Mustikasari, S.Kom., M.Kom.','R',24,CR)
y=H-296
head(30,y,'MASALAH'); t(175,y,'Keluhan tenggelam di ribuan ulasan penjual.')
y-=36; head(30,y,'DATA',BR); t(175,y,'PRDECT-ID (Sutoyo dkk., 2022), Kaggle, lisensi MIT.')
y-=12; rule(y); y-=32; head(30,y,'CARA KERJA'); y-=12
def box(x,y,ic,a,b):
    c.setFillColor('#FBF7EC'); c.roundRect(x,y-100,188,100,10,fill=1,stroke=0)
    if ic: img(ic,x+70,y-43,40)
    else:
        c.setFillColor(G); c.rect(x+68,y-39,30,32,fill=1,stroke=0); c.setFillColor(BR); c.rect(x+104,y-39,16,32,fill=1,stroke=0)
    for s,yy,f in ((a,y-68,'B'),(b,y-93,'R')):
        w=pdfmetrics.stringWidth(s,f,24); assert w<=186,(s,w); t(x+(188-w)/2,yy,s,f)
S=[((106,955,257,1106),'Ulasan asli','5.400'),((198,1237,294,1333),'Bersihkan','jadi 5.305'),(None,'Bagi data','4.197 | 1.108'),((509,1237,605,1333),'Jadi angka','bobot kata'),
((820,1237,916,1333),'Latih, pilih','3 cara disetel'),((106,1517,257,1668),'Uji akhir','1.108 ulasan'),((1130,1237,1226,1333),'Dipakai','puas/keluh')]
for i,s in enumerate(S):
    r,k=divmod(i,4); x=24+k*200+(100 if r else 0); box(x,y-r*108,*s)
    if k: t(x-16,y-r*108-60,'›','B',24,G)
y-=228; rule(y); y-=34
head(30,y,'HASIL (nilai F1, maks. 1)',BR); head(545,y,'UJI 1.108 ULASAN',BR); y-=30
rows=[('Cara','Latih','Uji (CI 95%)'),('Tebak terbanyak','0,33','0,36 (0,35–0,37)'),('Cari kata kunci','0,72','0,71 (0,68–0,74)'),('Logistic Reg.','0,96','–'),('Naive Bayes','0,95','–'),('Linear SVM','0,96','0,96 (0,95–0,98)')]
yy=y
for i,(a,b,d) in enumerate(rows):
    f='B' if i in(0,5) else 'R'; t(30,yy,a,f); t(245,yy,b,f); t(315,yy,d,f,max_w=535); yy-=27
for i,(a,b,d) in enumerate([('Asli','ditandai','lolos'),('Keluhan','616','12'),('Puas','27','453')]):
    f='B' if i==0 else 'R'; q=y-i*34; t(545,q,a,f); t(655,q,b,f); t(775,q,d,f,max_w=835)
y=yy-8; head(30,y,'ARTINYA BAGI PENJUAL'); y-=28
for s in ['98 dari 100 keluhan tertangkap; 96 dari 100 tanda keluhan benar.','Keluhan lolos lebih rugi daripada salah tanda. Batas skor: 0.','Ke keluhan: tidak, kurang, kecewa. Ke puas: bagus, mantap, aman.']: t(30,y,s); y-=27
y-=4; rule(y); y-=32; head(30,y,'KESIMPULAN',BR); y-=28
for s in ['Jauh lebih baik daripada mencari kata kunci,','sehingga membantu penjual menemukan keluhan.']: t(30,y,s,max_w=665); y-=27
y-=8; head(30,y,'PERLU DIINGAT'); y-=28
for s in ['Ulasan bernada campuran masih sulit; tetap tinjau.','Hanya data Tokopedia dari satu dataset.']: t(30,y,s,max_w=665); y-=27
c.drawImage('/mnt/user-data/outputs/qr_repo.png',682,34,132,132); t(678,14,'Kode & data','B',24,G)
print('sisa',y); c.save()
