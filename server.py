"""Запуск: python server.py  ->  http://localhost:8000"""
import json
import os
import time
import xml.etree.ElementTree as ET
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.request import Request, urlopen

CBR_URL = "https://www.cbr.ru/scripts/XML_daily.asp"
PAGE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "index.html")
cache = {"time": 0, "data": None}


def get_rates():
    if time.time() - cache["time"] > 600:  # не чаще раза в 10 минут
        req = Request(CBR_URL, headers={"User-Agent": "Mozilla/5.0"})
        with urlopen(req, timeout=10) as resp:
            root = ET.fromstring(resp.read())
        rates = {}
        for item in root.findall("Valute"):
            code = item.findtext("CharCode")
            if code in ("USD", "CNY", "KZT", "THB"):
                value = float(item.findtext("Value").replace(",", "."))
                rates[code] = value / int(item.findtext("Nominal"))
        cache.update(time=time.time(), data={"date": root.get("Date"), "rates": rates})
    return cache["data"]


class Handler(BaseHTTPRequestHandler):
    def send(self, code, kind, body):
        self.send_response(code)
        self.send_header("Content-Type", kind + "; charset=utf-8")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/api/rates":
            try:
                self.send(200, "application/json", json.dumps(get_rates()).encode())
            except Exception as error:
                self.send(502, "text/plain", str(error).encode())
        elif self.path.split("?")[0] in ("/", "/index.html"):
            with open(PAGE, "rb") as page:
                self.send(200, "text/html", page.read())
        else:
            self.send(404, "text/plain", b"Not found")


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    print(f"Откройте http://localhost:{port}")
    ThreadingHTTPServer(("0.0.0.0", port), Handler).serve_forever()
