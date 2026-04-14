import re

def clean_price(price_str):
    if isinstance(price_str, (int, float)): return float(price_str)
    cleaned = re.sub(r'[^\d.]', '', str(price_str))
    return float(cleaned) if cleaned else float('inf')

def analyze_and_compare(products, budget):
    if not products:
        return []

    valid_products = []
    for p in products:
        price = clean_price(p.get("price", "inf"))
        
        # Product ची किंमत बजेटच्या आत असली पाहिजे
        if price <= budget:
            p["price_val"] = price
            valid_products.append(p)

    if not valid_products:
        return []

    # 🎯 मुख्य बदल: इथे reverse=True टाकलं आहे.
    # यामुळे सर्वात स्वस्त (उदा. 500) दाखवण्याऐवजी, तो बजेटच्या जवळची किंमत आधी घेईल!
    sorted_list = sorted(valid_products, key=lambda x: x["price_val"], reverse=True)
    
    return sorted_list[:3]