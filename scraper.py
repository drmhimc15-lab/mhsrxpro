import requests
from bs4 import BeautifulSoup
import json
import time

# উদাহরণ হিসেবে প্রথম ৫টি ব্র্যান্ড পেজ স্ক্র্যাপ করার কোড (আপনি রেঞ্জ বাড়াতে পারেন)
BASE_URL = "https://medex.com.bd/brands?page="
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
}

medicines = []

for page in range(1, 6):  # পূর্ণ ডেটাবেজের জন্য পেজ সংখ্যা বাড়াতে হবে (যেমন: 1 থেকে 800)
    try:
        res = requests.get(f"{BASE_URL}{page}", headers=headers, timeout=15)
        soup = BeautifulSoup(res.text, "html.parser")
        
        cards = soup.select(".hoverable-block")
        for card in cards:
            name_el = card.select_one(".data-row-top")
            strength_el = card.select_one(".grey-ligten")
            generic_el = card.select_one(".data-row-strength")
            company_el = card.select_one(".data-row-company")
            price_el = card.select_one(".package-pricing")
            
            # ডোজ ফর্ম (Tablet, Capsule, Syrup ইত্যাদি) বের করা
            dosage_img = card.select_one(".dosage-icon img")
            dosage_form = dosage_img["title"] if dosage_img and dosage_img.has_attr("title") else ""

            medicines.append({
                "brand": name_el.get_text(strip=True) if name_el else "",
                "form": dosage_form,
                "strength": strength_el.get_text(strip=True) if strength_el else "",
                "generic": generic_el.get_text(strip=True) if generic_el else "",
                "company": company_el.get_text(strip=True) if company_el else "",
                "price": price_el.get_text(strip=True).replace("Unit Price :", "").strip() if price_el else ""
            })
        
        print(f"Page {page} done. Total: {len(medicines)}")
        time.sleep(1.5)  # সার্ভার ব্লক এড়াতে ১.৫ সেকেন্ড বিরতি
    except Exception as e:
        print(f"Error on page {page}: {e}")

# JSON ফাইলে সেভ করা
with open("medicines.json", "w", encoding="utf-8") as f:
    json.dump({
        "last_updated": time.strftime("%Y-%m-%d %H:%M:%S"),
        "count": len(medicines),
        "data": medicines
    }, f, ensure_ascii=False, indent=2)
