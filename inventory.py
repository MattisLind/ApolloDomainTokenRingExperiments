import csv, json
from pathlib import Path
from collections import Counter
counts=Counter()
parts=[]
def add(prefix,coords,note=''):
    for point in coords.split():
        x,y=map(int,point.split(','))
        counts[prefix]+=1
        parts.append([prefix+str(counts[prefix]),x,y,note])
add('J','390,1290 390,2310','BNC')
add('J','2810,1310','Card edge')
add('K','940,1310 940,1990','Magnecraft 172DIP-1C8?')
add('T','982,2300','MCL T1-6')
add('U','940,420','DM74S140N')
add('U','1920,633 1385,2190','SN75107AN?')
add('U','2210,2250','NE5532P')
add('Y','1550,270 2280,260','24.000 VM6-5')
add('Q','1455,609 1445,760 1300,925 1630,916 2385,595 2380,744 2560,902 2250,910','Check device and lead order')
add('Q','725,1595','Metal can, verify')
add('L','1281,645 2535,640','6.8 uH?')
add('L','1695,1244 2160,1238','Yellow axial, check uH')
add('R','685,382 1920,380')
add('R','1373,403 1226,693 1380,686 1533,694 1606,690 1683,688 1458,996 1535,996')
add('R','2455,395 2615,683 2460,686 2301,684 2223,679 2070,687 2383,984 2307,984')
add('R','925,998 925,1541 925,1610 648,1845 1211,1740 1283,1815 1132,2026 1209,2013')
add('R','1544,1932 1669,1940 1797,1937 1861,1932 1993,1938 2057,1935 2368,1940 2433,1935 2564,1920 2624,1915 2692,1930')
add('R','1574,2220 1865,2220 1995,2216 2056,2216 2368,2220 2431,2221 2496,2220 2564,2226 1401,2485 2149,2456')
add('RV','2210,1945','Blue adjuster, verify')
add('C','1382,966 1765,1014 1585,1166 2478,953 2073,1014')
add('C','2250,1164','Empty, likely missing 39 pF. Compare C3')
add('C','2300,1331 2300,1456 2300,1594 2300,1729','Check polarity')
add('C','1140,1804 2499,1959 1931,2174 1931,2275 2653,2200 2480,2445')
add('D','1134,1288 1923,1947 1674,2210 1735,2210','Check band')
add('X','940,719 1225,447 2608,437 1917,865 1917,935 1772,1167 2080,1167 942,1076 1123,1063 2212,2090 1144,2414 1142,2487 1572,2449 1741,2401 1733,2480 2227,2398','Glass axial, identify')
add('W','1763,686 1688,1007 2145,684 2148,1001 1732,1943 1395,2408','Single black band, link?')
add('P','1540,1450','Bare 2 x 8 pads')
add('W','1098,1960 1175,1808','Rear wire, inspect endpoints')
if __name__=='__main__':
    with open('parts.csv','x',newline='') as f:
        writer=csv.writer(f)
        writer.writerow(['Ref','X_px','Y_px','Observation','Value','Type / pinout','Notes'])
        writer.writerows(row+['','',''] for row in parts)
