# 沖水器地圖

在外面時用手機打開，找到離你最近、有開放廁所（最好有免治馬桶）的 7-ELEVEN。

- 用手機定位，列出附近 7-ELEVEN，依距離排序，可用 Google 地圖導航
- 門市清單與「有廁所」資訊來自 uniopen（統一超商）的公開門市檔，GitHub Actions 每兩週更新一次 `stores.json`
- 自己標記「有廁所」「有免治」與備註，存在手機瀏覽器（localStorage），可匯出/匯入備份

整個 app 是單一檔案 `index.html`（Leaflet 1.9.4 已內嵌），用 GitHub Pages 發布。
