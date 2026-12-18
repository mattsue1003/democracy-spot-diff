# 組合資料 → index.html；產生首頁縮圖
import json,os
from PIL import Image
D=os.path.dirname(os.path.abspath(__file__));W=os.path.join(D,'work')
EV={e['k']:e for e in json.load(open(os.path.join(W,'events.json')))}
ORDER=[('zhongli','zhongli','1977 年 11 月，地方選舉投票日，小鎮投票所的校門口。'),
('meilidao','formosa','1979 年 12 月 10 日世界人權日晚上，高雄街頭的遊行隊伍。'),
('dpp','dpp','1986 年 9 月 28 日，飯店會議廳裡的一場聚會。'),
('jieyan','martiallaw','1987 年 7 月 15 日，一家人在客廳看「解除戒嚴」的報紙。'),
('baojin','press','1988 年元旦，報攤上擺滿了新出刊的報紙。'),
('yanlun','speech','1989 年，雜誌社編輯部熬夜趕稿的晚上。'),
('yebaihe','wildlily','1990 年 3 月，中正紀念堂廣場上靜坐的大學生。'),
('zhongzhi','endmobilization','1991 年 5 月，公園涼亭裡，長輩看著「終止動員戡亂」的報紙。'),
('guohui','congress','1992 年 12 月，立法委員全面改選前，熱鬧的傳統市場。'),
('xingfa','article100','1992 年，機場入境大廳，多年不能回來的海外遊子終於回家。'),
('zhixuan','direct1996','1996 年 3 月 23 日，教室改成的投票所，第一次投票選總統。'),
('lunti','turnover2000','2000 年 3 月 18 日傍晚，社區活動中心裡的開票所。')]
items=[]
os.makedirs(os.path.join(D,'img/th'),exist_ok=True)
for im,ek,scene in ORDER:
    e=EV[ek];sp=json.load(open(os.path.join(W,'spots',im+'.json')))
    assert len(sp)==5,(im,len(sp))
    Image.open(os.path.join(D,'img',im+'_a.jpg')).resize((400,300),Image.LANCZOS).save(os.path.join(D,'img/th',im+'.jpg'),quality=80)
    items.append(dict(im=im,t=e['t'],yr=e['yr'],date=e['date'],loc=e['loc'],what=e['what'],impact=e['impact'],talk=e['talk'],
      scene=scene,sp=sp,yt=e['yt'],st=e['st'],len=e['len'],vt=e['vt'],src=e['src']))
s=open(os.path.join(D,'src.html')).read().replace('__DATA__',json.dumps({'items':items},ensure_ascii=False))
open(os.path.join(D,'index.html'),'w').write(s);print('ok',len(items))
