import gradio as gr
import re
import time
from voice_system import speak, listen
from api_google import search_all_sites
from product_analyzer import analyze_and_compare

# सेल्समन लॉजिक
def get_salesman_question(product):
    p = product.lower()
    if any(x in p for x in ['laptop', 'mobile', 'phone', 'pc', 'tablet', 'tv', 'earphones', 'headphones']):
        return f"Excellent choice! For the {product}, do you have a preferred Brand like Apple or Samsung? And what about specs like RAM or Storage?"
    elif any(x in p for x in ['shirt', 'tshirt', 'jeans', 'dress', 'shoes', 'sneakers', 'saree', 'jacket']):
        return f"Nice! For the {product}, is it for Men, Women, or Kids? Any specific size or color you are looking for?"
    else:
        return f"Great! Any specific brand or features you want in the {product}?"

# 🎧 Main Siri-Style Engine (Auto-Triggered)
def run_creva_engine(history):
    history = []
    history.append({"role": "assistant", "content": "🤖 **CREVA Status:** Always Listening... 🟢<br>Say **'Hi CREVA'** or **'Hello'** to start."})
    yield history

    while True:
        # १. बॅकग्राउंडमध्ये Wake Word शोधणे
        wake_text = listen("en-IN")
        
        # 🎯 Smart Wake Words (गुगलने ऐकलेले चुकीचे शब्दही इथे टाकले आहेत)
        wake_words = ["creva", "kreva", "hello", "hi", "hey", "kare", "hike", "crava"]
        
        if wake_text and any(word in wake_text.lower() for word in wake_words):
            
            # WAKE UP!
            msg = "Yes Shree! I am here. What do you want to buy today?"
            history.append({"role": "user", "content": f"🎤 {wake_text}"})
            history.append({"role": "assistant", "content": f"🤖 **CREVA:** {msg}"})
            yield history
            speak(msg)

            # २. प्रॉडक्ट नाव ऐकणे
            product = listen("en-IN")
            if not product:
                continue
            history.append({"role": "user", "content": f"🎤 {product}"})
            yield history

            # ३. फिल्टर्स विचारणे
            q = get_salesman_question(product)
            history.append({"role": "assistant", "content": f"🤖 **CREVA:** {q}"})
            yield history
            speak(q)
            
            specs = listen("en-IN") or ""
            history.append({"role": "user", "content": f"🎤 {specs}"})
            yield history

            # ४. बजेट विचारणे
            b_msg = "What is your maximum budget?"
            history.append({"role": "assistant", "content": f"🤖 **CREVA:** {b_msg}"})
            yield history
            speak(b_msg)
            
            budget_text = listen("en-IN")
            history.append({"role": "user", "content": f"🎤 {budget_text}"})
            yield history

            # ५. प्रोसेसिंग आणि रिझल्ट्स
            nums = re.findall(r'\d+', budget_text.replace(',', ''))
            if nums:
                budget_val = max([int(n) for n in nums])
                if 'k' in budget_text.lower() and budget_val < 1000: 
                    budget_val *= 1000
                elif 'lakh' in budget_text.lower() and budget_val < 100:
                    budget_val *= 100000
                
                search_query = f"{product} {specs}".strip()
                speak(f"Finding the best {search_query} for you...")
                
                results = analyze_and_compare(search_all_sites(search_query), budget_val)
                
                if results:
                    result_md = "### 🛍️ Matches Found:\n\n"
                    for item in results:
                        result_md += f"**{item['name']}** - ₹{item['price_val']}\n"
                        if item['image']:
                            result_md += f"<br><img src='{item['image']}' width='120' style='border-radius:8px; margin:5px 0;'/><br>\n"
                        result_md += f"🔗 <a href='{item['link']}' target='_blank' style='display:inline-block; margin-top:5px; padding: 6px 12px; background-color: #4F46E5; color: white; border-radius: 5px; text-decoration: none; font-weight: bold;'>🛒 Buy on {item['source']}</a>\n\n---\n"
                    
                    history.append({"role": "assistant", "content": result_md})
                    yield history
                    speak("I found some great options for you. Check the screen!")
                else:
                    msg_err = f"Sorry, no matches found for {search_query}."
                    history.append({"role": "assistant", "content": f"🤖 **CREVA:** {msg_err}"})
                    yield history
                    speak(msg_err)
            else:
                speak("I didn't catch the exact amount.")
            
            # काम संपल्यावर तो आपोआप स्टँडबाय (Standby) वर जाईल!
            speak("I'm going back to standby. Just say 'Hi CREVA' when you need me again.")
            time.sleep(1)

# --- UI Layout ---
with gr.Blocks(theme=gr.themes.Soft(), title="CREVA Hands-Free") as demo:
    gr.HTML("<center><h1 style='color: #1E293B;'>🎙️ CREVA AI</h1><p style='color: #64748B;'>Status: Always Listening... 🟢</p></center>")
    
    chatbot = gr.Chatbot(height=600, show_label=False)
    
    # प्रोग्राम रन केल्यावर हे आपोआप चालू होईल
    demo.load(run_creva_engine, inputs=[chatbot], outputs=[chatbot])

demo.launch()