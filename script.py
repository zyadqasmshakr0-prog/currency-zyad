import streamlit as st
import requests
from num2words import num2words

# إعداد الصفحة
st.set_page_config(page_title="محول العملات العالمي", page_icon="💱")

# جلب الأسعار وتخزينها مؤقتاً
@st.cache_data
def get_rates():
    try:
        url = "https://api.exchangerate-api.com/v4/latest/USD"
        response = requests.get(url, timeout=30)
        rates = response.json().get('rates', {})
        # إضافة الأسعار المحلية
        rates['YER_SANAA'] = 530.0
        rates['YER_ADEN'] = 1650.0
        return rates
    except:
        return None

live_rates = get_rates()

# القائمة الشاملة
currencies = {
    "🇾🇪 ريال يمني (صنعاء)": "YER_SANAA",
    "🇾🇪 ريال يمني (عدن)": "YER_ADEN",
    "🇺🇸 دولار أمريكي": "USD", "🇪🇺 يورو": "EUR", "🇸🇦 ريال سعودي": "SAR",
    "🇦🇪 درهم إماراتي": "AED", "🇪🇬 جنيه مصري": "EGP", "🇰🇼 دينار كويتي": "KWD",
    "🇴🇲 ريال عماني": "OMR", "🇶🇦 ريال قطري": "QAR", "🇧🇭 دينار بحريني": "BHD",
    "🇯🇴 دينار أردني": "JOD", "🇲🇦 درهم مغربي": "MAD", "🇩🇿 دينار جزائري": "DZD",
    "🇹🇳 دينار تونسي": "TND", "🇱🇧 ليرة لبنانية": "LBP", "🇮🇶 دينار عراقي": "IQD",
    "🇬🇧 جنيه إسترليني": "GBP", "🇯🇵 ين ياباني": "JPY", "🇨🇳 يوان صيني": "CNY",
    "🇨🇭 فرنك سويسري": "CHF", "🇨🇦 دولار كندي": "CAD", "🇦🇺 دولار أسترالي": "AUD"
}

st.title("💱 محول العملات العالمي الشامل")

# المدخلات
amount = st.number_input("أدخل المبلغ:", min_value=0.0, format="%.2f")
col1, col2 = st.columns(2)
with col1:
    from_curr = st.selectbox("من عملة:", list(currencies.keys()))
with col2:
    to_curr = st.selectbox("إلى عملة:", list(currencies.keys()))

if st.button("تحويل الآن"):
    if live_rates:
        val_from = currencies[from_curr]
        val_to = currencies[to_curr]
        
        result = (amount / live_rates[val_from]) * live_rates[val_to]
        
        st.success(f"النتيجة: {result:,.2f} {val_to}")
        # التفقيط (كتابة الرقم)
        st.write("النتيجة كتابةً:", num2words(round(result, 2), lang='ar'))
    else:
        st.error("تعذر الاتصال بخادم أسعار العملات.")

