import json, os, re, smtplib
from email.mime.text import MIMEText
from pathlib import Path
from urllib.parse import urlparse, parse_qs
import requests
from bs4 import BeautifulSoup

ROOT = Path(__file__).parent
PRODUCTS = json.loads((ROOT / "products.json").read_text(encoding="utf-8"))
STATE_FILE = ROOT / "last_prices.json"

def extract_price(html):
    soup = BeautifulSoup(html, "html.parser")
    text = soup.get_text(" ", strip=True)
    patterns = [r'"price"\s*:\s*"?([0-9,]+)', r'(?:NT\$|NTD|TWD|價格)\s*([0-9,]+)']
    for pattern in patterns:
        match = re.search(pattern, html, re.I) or re.search(pattern, text, re.I)
        if match:
            return int(match.group(1).replace(',', ''))
    raise ValueError("找不到商品價格，可能需要更新解析規則")

def google_judge(product, current_price):
    # 預留 Google API：設定 GOOGLE_API_URL 與 GOOGLE_API_KEY 後即可接入。
    # 若未設定，使用可靠且透明的本地價格比較規則。
    api_url, api_key = os.getenv("GOOGLE_API_URL"), os.getenv("GOOGLE_API_KEY")
    if api_url and api_key:
        response = requests.post(api_url, headers={"Authorization": f"Bearer {api_key}"}, json={
            "url": product["url"], "original_price": product["original_price"], "current_price": current_price
        }, timeout=30)
        response.raise_for_status()
        return bool(response.json().get("on_sale"))
    return product["original_price"] > 0 and current_price < product["original_price"]

def send_email(subject, body):
    host, port = os.environ["SMTP_HOST"], int(os.getenv("SMTP_PORT", "587"))
    msg = MIMEText(body, "plain", "utf-8"); msg["Subject"] = subject
    msg["From"], msg["To"] = os.environ["SMTP_USER"], os.environ["MAIL_TO"]
    with smtplib.SMTP(host, port) as server:
        server.starttls(); server.login(os.environ["SMTP_USER"], os.environ["SMTP_PASSWORD"])
        server.send_message(msg)

def main():
    state = json.loads(STATE_FILE.read_text()) if STATE_FILE.exists() else {}
    deals = []
    for product in PRODUCTS:
        code = parse_qs(urlparse(product["url"]).query).get("productCode", [product["url"]])[0]
        html = requests.get(product["url"], headers={"User-Agent": "Mozilla/5.0"}, timeout=30).text
        price = extract_price(html)
        if google_judge(product, price) and str(state.get(code)) != str(price):
            deals.append(f"{code}\n目前價格：NT$ {price:,}\n原價：NT$ {product['original_price']:,}\n{product['url']}")
        state[code] = price
    STATE_FILE.write_text(json.dumps(state, ensure_ascii=False, indent=2), encoding="utf-8")
    if deals: send_email("UNIQLO 特價通知", "\n\n".join(deals))

if __name__ == "__main__": main()
