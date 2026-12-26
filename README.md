# UNIQLO 特價通知爬蟲

在 `products.json` 修改商品 URL 與 `original_price`（原價）。原價填 0 代表不判定特價。

到 GitHub repo 的 Settings → Secrets and variables → Actions 設定：

- `SMTP_HOST`：SMTP 主機，例如 Gmail 為 `smtp.gmail.com`
- `SMTP_PORT`：通常 `587`
- `SMTP_USER`：寄件信箱
- `SMTP_PASSWORD`：SMTP app password（不要放一般登入密碼）
- `GOOGLE_API_URL`、`GOOGLE_API_KEY`：選用，供未來接 Google API 判斷價格

Actions 每 30 分鐘執行一次，也可手動執行。首次執行前請先把每項商品的原價填好。
