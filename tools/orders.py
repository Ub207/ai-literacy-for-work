import csv,io
rows = [
("ORD-1101","2026-11-02","Al-Noor School","A4 paper (ream)",20,1150,"paid"),
("ORD-1102","2026-11-03","Zara Ahmed","Gel pens (pack of 10)",2,650,"paid"),
("ORD-1103","2026-11-04","Bilal Traders","Printer ink cartridge",3,2600,"paid"),
("ORD-1104","2026-11-05","Bright Future Academy","Registers (200 pages)",40,320,"unpaid"),
("ORD-1105","2026-11-06","Hamza Khan","Scientific calculator",1,4200,"paid"),
("ORD-1106","2026-11-07","Al-Noor School","Whiteboard markers (box)",10,900,"paid"),
("ORD-1107","2026-11-09","Sana Iqbal","Notebooks (pack of 5)",4,750,"paid"),
("ORD-1107","2026-11-09","Sana Iqbal","Notebooks (pack of 5)",4,750,"paid"),
("ORD-1108","2026-11-10","City Clinic","A4 paper (ream)",10,1150,"unpaid"),
("ORD-1109","2026-11-11","Usman Ali","Geometry box",2,850,"paid"),
("ORD-1110","2026-11-12","Bright Future Academy","Gel pens (pack of 10)",15,650,"paid"),
("ORD-1111","2026-11-13","Hira Shah","Registers (200 pages)",10,320,"paid"),
("ORD-1112","2026-11-17","Sana Iqbal","Notebooks (pack of 5)",2,750,"paid"),
("ORD-1113","2026-11-18","Kamran Malik","Office chair mat",1,6500,"paid"),
("ORD-1114","2026-11-18","Al-Noor School","Printer ink cartridge",4,2600,"unpaid"),
("ORD-1115","2026-11-19","Zara Ahmed","Sticky notes (pack)",3,450,"paid"),
("ORD-1116","2026-11-20","City Clinic","Whiteboard markers (box)",5,900,"paid"),
("ORD-1117","2026-11-23","Hamza Khan","A4 paper (ream)",3,1150,"paid"),
("ORD-1118","2026-11-24","Bilal Traders","A4 paper (ream)",25,1150,"paid"),
("ORD-1119","2026-11-25","Usman Ali","Scientific calculator",1,4200,"returned"),
("ORD-1120","2026-11-26","Bright Future Academy","Whiteboard markers (box)",8,900,"unpaid"),
("ORD-1121","2026-11-27","Hira Shah","Gel pens (pack of 10)",6,650,"paid"),
("ORD-1122","2026-11-27","Al-Noor School","Registers (200 pages)",30,320,"paid"),
("ORD-1123","2026-11-28","Kamran Malik","Printer ink cartridge",2,2600,"paid"),
]
out=io.StringIO(); w=csv.writer(out,lineterminator="\n")
w.writerow(["order_id","date","customer","item","qty","unit_price_rs","line_total_rs","status"])
for r in rows:
    tot=r[4]*r[5]
    if r[0]=="ORD-1115": tot=1530  # planted error: should be 1350
    w.writerow([*r[:6],tot,r[6]])
open("repo/case/orders-november.csv","w").write(out.getvalue())
# key
seen=set(); clean=[]
for r in rows:
    if r[0] in seen: continue
    seen.add(r[0]); clean.append(r)
def t(r): return r[4]*r[5]
paid=sum(t(r) for r in clean if r[6]=="paid")
unpaid=sum(t(r) for r in clean if r[6]=="unpaid")
ret=sum(t(r) for r in clean if r[6]=="returned")
naive_paid=0
for r in rows:
    tot=1530 if r[0]=="ORD-1115" else t(r)
    if r[6]=="paid": naive_paid+=tot
naive_all=sum((1530 if r[0]=="ORD-1115" else t(r)) for r in rows)
from collections import defaultdict
items=defaultdict(int)
for r in clean:
    if r[6]=="paid": items[r[3]]+=t(r)
cust=defaultdict(int)
for r in clean:
    if r[6] in("paid","unpaid"): cust[r[2]]+=t(r)
print("orders unique",len(clean),"rows",len(rows))
print("paid",paid,"unpaid",unpaid,"returned",ret,"paid+unpaid",paid+unpaid)
print("naive paid (dup+wrong total)",naive_paid,"naive all rows",naive_all)
print("items paid", sorted(items.items(),key=lambda x:-x[1]))
print("cust", sorted(cust.items(),key=lambda x:-x[1])[:5])
print("unpaid list",[ (r[0],r[2],t(r)) for r in clean if r[6]=="unpaid"])
