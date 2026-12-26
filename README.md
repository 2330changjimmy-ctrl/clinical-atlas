# 臨床假設索引

[開啟 3D 人體臨床假設索引](https://2330changjimmy-ctrl.github.io/clinical-atlas/)
互動式 3D 人體定位，支援繁體中文搜尋、語音辨識與原始 PDF 對照。位置僅供建立臨床假設，無法單獨確認或排除病因。瀏覽器可能將語音交給外部服務處理，請勿提供個人資料。

## 更新方位內容

1. 在 GitHub 開啟 [pages.json](pages.json)，點鉛筆編輯，搜尋方位編號，例如 K05。
2. 修改 title、sub 或 rows 的文字。保留編號與 JSON 語法。各項以「·」分隔，增加或刪除項目請同步修改 n。rel 是相關方位編號。
3. 若原始清單也有新版，請替換 根目錄中對應的 PDF 並核對 page。file 的 0 至 3 依序是頭頸肩胸、手肘至手指、腰骨盆髖大腿、膝至腳趾。頁碼從封面第 1 頁起算。
4. 建議在分支修改，執行 npm ci 和 npm run build 檢查資料後再合併。GitHub Pages 設為從 main 分支的 /(root) 發布時，合併後會自動更新。純文字及 PDF 修改無須重新打包。若誤改可從 Git 歷史還原。

## 修改功能

使用 Node.js 22 和 Python 3。執行 npm ci、npm run build、npm start，在瀏覽器開啟 http://localhost:3000/ 。已使用該連接埠時可用 python3 -m http.server 3001。

- locations.js 管理定位、搜尋和區域對照。新增方位要同步檢查對應區域。
- model.js 與 mesh.json 負責模型。網格改製自 [MakeHuman](https://github.com/makehumancommunity/makehuman/tree/master/makehuman/data/3dobjs) 的 CC0 基礎模型。
- main.js、index.html、style.css 管理網頁。修改後執行 npm run build，將 原始碼和 app.js 的變更一併提交。
- 圖示使用 Lucide，授權聲明附於 app.js。

首次發布請到 Settings → Pages → Deploy from a branch 選擇 main 和 /(root)，儲存後在 Actions 確認部署成功。
