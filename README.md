# UNIQLO 特價通知爬蟲

在 `products.json` 修改商品 URL 與 `original_price`（原價）。原價填 0 代表不判定特價。

到 GitHub repo 的 Settings → Secrets and variables → Actions 設定：

- `SMTP_HOST`：SMTP 主機，例如 Gmail 為 `smtp.gmail.com`
- `SMTP_PORT`：通常 `587`
- `SMTP_USER`：寄件信箱
- `SMTP_PASSWORD`：SMTP app password（不要放一般登入密碼）
- `GOOGLE_API_KEY` 或 `GEMINI_API_KEY`：在 [Google AI Studio](https://aistudio.google.com/apikey) 建立 Gemini API 金鑰，再以其中一個名稱加入 GitHub Actions Secret。

設定金鑰後，程式會用 Gemini 的 URL Context 查詢 UNIQLO 台灣官網目前售價。若 Gemini 無法確認售價，或沒有設定金鑰，程式會用 Chromium 載入商品頁並讀取現價欄位。取得的售價會與 `original_price` 比較。查價失敗時，Actions 會記錄警告並繼續處理其他商品。

預設模型為 `gemini-3.5-flash-lite`。若需要換模型，可在 Actions Variables 設定 `GOOGLE_MODEL`。Gemini 查詢可能依帳戶方案計費。

Gemini 專案若有 Google 搜尋額度，可在 Actions Variables 設定 `GOOGLE_SEARCH_ENABLED` 為 `true`，讓查價時也能使用搜尋。

Actions 每 30 分鐘執行一次，也可手動執行。首次執行前請先把每項商品的原價填好。
