# 大家來找碴・民主的腳步（1977–2000）

- 開啟：本機 `python3 -m http.server` 後開 index.html（YouTube 嵌入需 http/https，不能用 file://）
- 修改內容：work/events.json（事件文字、影片 yt/st/len）→ `python3 build.py` 產生 index.html 與 img/th 縮圖
- 圖片：Gemini Nano Banana 3（Chrome 登入帳號）生成原圖 work/raw/*_a.jpg，再用 Gemini 編輯器下 5 項修改指令得 *_b.jpg
  - `work/build_spots.sh`：用 comp.py 只把 5 個差異貼回原圖，輸出 img/*_a|b.jpg（1440×1080）與 work/spots/*.json 熱區
  - `python3 work/verify.py`：獨立驗證，每張圖所有差異像素都在熱區內、每個熱區都有真實差異（目前 12/12 ALL OK）
  - work/check/*.jpg：左右對照＋紅圈檢查圖
- 影片：12 支都在內建瀏覽器實測可嵌入播放（2026-12-18）；刑法一百條原主片 aRvdXItMLuU（台視）嵌入會被擋，已換華視專題 xrc8EsyTNKs 648 秒起
- 已上線 https://mattsue1003.github.io/democracy-spot-diff/（2026-12-18）；未做宣傳圖、未發文
