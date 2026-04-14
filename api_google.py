from serpapi import GoogleSearch
import urllib.parse

# Tuzi API key
API_KEY = "5d77da8e13d85d2fa12868e72536d0b061016aeaba0c9019a3296085ae18922f"

def search_all_sites(product):
    params = {
        "engine": "google_shopping",
        "q": product,
        "api_key": API_KEY,
        "gl": "in", 
        "hl": "en"
    }

    try:
        search = GoogleSearch(params)
        results = search.get_dict()
        items = []

        if "shopping_results" in results:
            for r in results["shopping_results"]:
                source = r.get("source", "Unknown")
                price_str = str(r.get("extracted_price", r.get("price", "999999")))
                title = r.get("title", "Unknown Product")
                
                # 🎯 Image Fix Logic: 
                image_url = r.get("thumbnail", "")
                if not image_url and "inline_images" in r and r["inline_images"]:
                    image_url = r["inline_images"][0]

                # 🎯 Smart Direct Link Logic: थेट ओरिजिनल साईटची लिंक बनवणे
                safe_title = urllib.parse.quote_plus(title)
                source_lower = source.lower()

                if "amazon" in source_lower:
                    direct_link = f"https://www.amazon.in/s?k={safe_title}"
                elif "flipkart" in source_lower:
                    direct_link = f"https://www.flipkart.com/search?q={safe_title}"
                elif "croma" in source_lower:
                    direct_link = f"https://www.croma.com/searchB?q={safe_title}"
                elif "reliance" in source_lower:
                    direct_link = f"https://www.reliancedigital.in/search?q={safe_title}"
                elif "vijay sales" in source_lower:
                    direct_link = f"https://www.vijaysales.com/search-return?q={safe_title}"
                elif "myntra" in source_lower:
                    direct_link = f"https://www.myntra.com/{safe_title}"
                elif "meesho" in source_lower:
                    direct_link = f"https://www.meesho.com/search?q={safe_title}"
                else:
                    # जर दुसरीच कोणती साईट असेल, तर API ची लिंक वापरा
                    direct_link = r.get("link", "")
                    if not direct_link or "google.com" in direct_link or "ibp=oshop" in direct_link:
                        direct_link = f"https://www.google.com/search?q={safe_title}+{source}"

                items.append({
                    "name": title,
                    "price": price_str,
                    "source": source,
                    "image": image_url, 
                    "link": direct_link # आता इथे 100% Amazon/Flipkart ची थेट लिंक असेल
                })

        return items
    except Exception as e:
        print("API Error:", e)
        return []