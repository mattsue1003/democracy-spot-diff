#!/bin/zsh
# 重建 12 組找碴圖與熱區：A=Gemini(Nano Banana 3) 原圖，B=Gemini 依 5 項指示修改後的圖；只把 5 個差異區塊貼回 A
set -e; cd "$(dirname $0)"
python3 comp.py zhongli  raw/zhongli_a.jpg  raw/zhongli_b.jpg  5 --merge 4,5,6
python3 comp.py meilidao raw/meilidao_a.jpg raw/meilidao_b.jpg 5 --dil 0.005
python3 comp.py dpp      raw/dpp_a.jpg      raw/dpp_b.jpg      5 --merge 1,3
python3 comp.py jieyan   raw/jieyan_a.jpg   raw/jieyan_b.jpg   5
python3 comp.py baojin   raw/baojin_a.jpg   raw/baojin_b.jpg   5 --cut 525:950
python3 comp.py yanlun   raw/yanlun_a.jpg   raw/yanlun_b.jpg   5 --merge 3,5
python3 comp.py yebaihe  raw/yebaihe_a.jpg  raw/yebaihe_b.jpg  5 --cut h590:1440
python3 comp.py zhongzhi raw/zhongzhi_a.jpg raw/zhongzhi_b.jpg 5 --cut h1300:1460
python3 comp.py guohui   raw/guohui_a.jpg   raw/guohui_b.jpg   5 --merge 5,6,7,8 --skip 0
python3 comp.py xingfa   raw/xingfa_a.jpg   raw/xingfa_b.jpg   5 --thr 25
python3 comp.py zhixuan  raw/zhixuan_a2.jpg raw/zhixuan_b.jpg  5
python3 comp.py lunti    raw/lunti_a.jpg    raw/lunti_b.jpg    5
