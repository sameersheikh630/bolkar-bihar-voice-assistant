from flask import Flask, render_template, request, jsonify
import re

app = Flask(__name__)

PORTAL_URL = "https://serviceonline.bihar.gov.in/"

def answer_for(message, language="hi-IN"):
    text = (message or "").strip().lower()
    if not text:
        return {
            "reply": "मुझे आपकी बात सुनाई नहीं दी। कृपया थोड़ा धीरे और साफ़ बोलें, या नीचे लिखकर भेजें।",
            "title": "फिर से कोशिश करें",
            "items": [],
            "link": None
        }

  
    income_words = ["income", "आय", "आय प्रमाण", "कमाई", "aay", "aaye", "आय सर्टिफिकेट"]

    if any(w in text for w in income_words) or ("certificate" in text and "income" in text):
        return {
            "reply": (
                "बिहार में आय प्रमाण-पत्र के लिए ServicePlus पोर्टल पर आवेदन कर सकते हैं। "
                "आवेदन अंचल, अनुमंडल या जिला स्तर पर उपलब्ध सेवा के अनुसार किया जाता है। "
                "राजस्व अधिकारी स्तर की सेवा के आधिकारिक विवरण में आवेदन के बाद "
                "10 दिन की समय-सीमा दी गई है, सरकारी छुट्टियों को छोड़कर। "
                "अंतिम दस्तावेज और प्रक्रिया पोर्टल पर जाँचें।"
            ),
            "title": "आय प्रमाण-पत्र: पूरी जानकारी",
            "items": [
                "पहचान प्रमाण: आधार, वोटर ID, PAN, पासपोर्ट या अन्य स्वीकृत पहचान पत्र",
                "Form-XVII स्व-शपथ पत्र",
                "वेतन पर्ची या पेंशन पर्ची, यदि लागू हो",
                "आयकर रिटर्न, यदि लागू हो",
                "भरा हुआ आवेदन पत्र और आवश्यक संलग्नक",
                "अन्य आय संबंधी रिकॉर्ड, यदि आवश्यक हों",
                "आवेदन ऑनलाइन, RTPS काउंटर या Kiosk से किया जा सकता है"
            ],
            "link": PORTAL_URL,
            "link_label": "बिहार ServicePlus आधिकारिक पोर्टल"
        }

    caste_words = [
        "caste", "जाति", "जाति प्रमाण", "jati",
        "jaati", "caste certificate"
    ]

    if any(w in text for w in caste_words):
        return {
            "reply": (
                "बिहार में जाति प्रमाण-पत्र के लिए ServicePlus पोर्टल "
                "पर ऑनलाइन आवेदन कर सकते हैं। आवेदन राजस्व अधिकारी "
                "अर्थात अंचल स्तर से शुरू किया जा सकता है। "
                "आवेदन में अपनी व्यक्तिगत जानकारी, परिवार और जाति "
                "से संबंधित विवरण सही भरें। आवश्यक दस्तावेज और "
                "पात्रता की पुष्टि आधिकारिक पोर्टल पर करें।"
            ),
            "title": "जाति प्रमाण-पत्र: आवेदन की जानकारी",
            "items": [
                "आवेदन फॉर्म और Form-II स्व-शपथ पत्र",
                "पिता या पूर्वज के जाति संबंधी राजस्व अभिलेख",
                "खतियान या अन्य भूमि संबंधी दस्तावेज, यदि उपलब्ध हों",
                "आवेदक का फोटो और मांगी गई व्यक्तिगत जानकारी",
                "अभिलेख उपलब्ध न होने पर पोर्टल में दिए गए वैकल्पिक सत्यापन विकल्प देखें",
                "आवेदन की स्थिति Reference Number से ट्रैक करें"
            ],
            "link": PORTAL_URL,
            "link_label": "बिहार ServicePlus आधिकारिक पोर्टल"
        }


    if any(w in text for w in ["जाति", "caste", "jati"]):
        return {
            "reply": "बिहार में जाति प्रमाण-पत्र की सेवा ServicePlus पोर्टल पर उपलब्ध है। सही स्तर — अंचल, अनुमंडल या जिला — चुनना ज़रूरी है। दस्तावेज़ों की अंतिम सूची आधिकारिक पोर्टल पर जाँचें।",
            "title": "जाति प्रमाण-पत्र",
            "items": ["पहचान और पते से जुड़े प्रमाण तैयार रखें", "परिवार/जाति से संबंधित सहायक रिकॉर्ड, यदि माँगा जाए", "आवेदन से पहले आधिकारिक निर्देश पढ़ें"],
            "link": PORTAL_URL,
            "link_label": "बिहार ServicePlus आधिकारिक पोर्टल"
        }

    if any(w in text for w in ["residence", "निवास", "आवासीय", "niwas"]):
        return {
            "reply": "बिहार में आवासीय प्रमाण-पत्र के लिए ServicePlus पोर्टल पर आवेदन किया जा सकता है। अपने जिले और अंचल के अनुसार सही सेवा चुनें। आवश्यक दस्तावेज़ों की पुष्टि पोर्टल पर करें।",
            "title": "आवासीय प्रमाण-पत्र",
            "items": ["पहचान का प्रमाण", "पते/निवास से संबंधित प्रमाण", "फोटो या अन्य दस्तावेज़, यदि पोर्टल माँगे"],
            "link": PORTAL_URL,
            "link_label": "बिहार ServicePlus आधिकारिक पोर्टल"
        }

    if any(w in text for w in ["status", "स्थिति", "track", "application id", "आवेदन"]):
        return {
            "reply": "आवेदन की स्थिति देखने के लिए आधिकारिक ServicePlus पोर्टल खोलें और Track Application Status विकल्प देखें। अपना आवेदन संदर्भ नंबर तैयार रखें। अपना OTP या पासवर्ड किसी के साथ साझा न करें।",
            "title": "आवेदन की स्थिति",
            "items": ["आवेदन संदर्भ नंबर तैयार रखें", "केवल आधिकारिक पोर्टल पर जानकारी दर्ज करें", "OTP और पासवर्ड गोपनीय रखें"],
            "link": PORTAL_URL,
            "link_label": "स्थिति जाँचने के लिए आधिकारिक पोर्टल"
        }

    return {
        "reply": "मैं अभी बिहार की आय, जाति और आवासीय प्रमाण-पत्र सेवाओं में मदद कर सकता हूँ। उदाहरण के लिए बोलें: 'मुझे आय प्रमाण-पत्र बनवाना है'। आप हिंदी और Hinglish मिलाकर भी पूछ सकते हैं।",
        "title": "मैं इन सेवाओं में मदद कर सकता हूँ",
        "items": ["आय प्रमाण-पत्र", "जाति प्रमाण-पत्र", "आवासीय प्रमाण-पत्र", "आवेदन की स्थिति"],
        "link": PORTAL_URL,
        "link_label": "बिहार ServicePlus आधिकारिक पोर्टल"
    }

@app.get("/")
def home():
    return render_template("index.html")

@app.post("/api/ask")
def ask():
    data = request.get_json(silent=True) or {}
    message = data.get("message", "")
    language = data.get("language", "hi-IN")
    result = answer_for(message, language)
    return jsonify(result)

@app.get("/health")
def health():
    return jsonify({"status": "ok", "app": "BolKar"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
