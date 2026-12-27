"""Configurable product price tracker using requests and BeautifulSoup."""
import csv,json,re,time
from datetime import datetime,timezone
from pathlib import Path
import requests
from bs4 import BeautifulSoup
CONFIG=Path("products.json"); HISTORY=Path("price_history.csv")
UA="PythonPriceTracker/1.0 (educational project; respectful low-volume requests)"
def parse_price(text):
 m=re.search(r"\d+(?:\.\d{1,2})?",text.replace(",",""))
 if not m:raise ValueError(f"No numeric price found in {text!r}")
 return float(m.group())
def load_products():
 if not CONFIG.exists():raise FileNotFoundError("products.json not found. Copy products.example.json to products.json.")
 with CONFIG.open(encoding="utf-8") as f:data=json.load(f)
 if not isinstance(data,list):raise ValueError("products.json must contain a list.")
 return data
def fetch_price(session,item):
 response=session.get(item["url"],timeout=20);response.raise_for_status()
 soup=BeautifulSoup(response.text,"html.parser");node=soup.select_one(item["price_selector"])
 if node is None:raise ValueError("Price selector not found: "+item["price_selector"])
 return parse_price(node.get_text(" ",strip=True))
def append(rows):
 exists=HISTORY.exists()
 with HISTORY.open("a",newline="",encoding="utf-8") as f:
  w=csv.DictWriter(f,fieldnames=["checked_at","name","url","price","target_price","target_met"])
  if not exists:w.writeheader()
  w.writerows(rows)
def main():
 rows=[];items=load_products()
 with requests.Session() as session:
  session.headers.update({"User-Agent":UA,"Accept":"text/html"})
  for i,item in enumerate(items):
   if not all(item.get(k) for k in ("name","url","price_selector")):
    print(f"Skipping item {i+1}: required field missing.");continue
   try:
    price=fetch_price(session,item);target=item.get("target_price");met=target is not None and price<=float(target)
    rows.append({"checked_at":datetime.now(timezone.utc).isoformat(timespec="seconds"),"name":item["name"],"url":item["url"],"price":f"{price:.2f}","target_price":target if target is not None else "","target_met":met})
    print(f"{item['name']}: {price:.2f}"+(" — target reached!" if met else ""))
   except (requests.RequestException,ValueError,KeyError) as exc:print(f"{item.get('name','Product')}: ERROR — {exc}")
   if i<len(items)-1:time.sleep(3)
 if rows:append(rows);print(f"Saved {len(rows)} price checks to {HISTORY.resolve()}")
if __name__=="__main__":main()
