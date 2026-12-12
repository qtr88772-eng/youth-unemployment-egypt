# -*- coding: utf-8 -*-
"""
نسخة Streamlit المختصرة — نفس محتوى الباوربوينت المختصر (10 شرائح)
مشروع السلاسل الزمنية: بطالة الشباب في مصر (1991–2025)
تشغيل:  streamlit run app_short.py
"""
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import streamlit as st

# ================= البيانات (World Bank WDI via FRED) =================
YEARS = list(range(1991, 2026))
RATE = [27.138,25.380,30.887,31.078,30.963,25.578,24.011,23.265,20.445,24.998,
        27.632,26.400,29.399,28.348,31.222,30.516,25.076,25.536,25.219,24.583,
        29.426,34.439,34.120,32.198,34.160,33.655,32.644,26.252,20.631,18.463,
        18.210,16.342,17.153,17.291,18.293]
df = pd.DataFrame({"Year": YEARS, "Rate": RATE})
df["Difference"] = df["Rate"].diff()
df["MA3"] = df["Rate"].rolling(3).mean()

t = np.arange(1, 36)
A = np.vstack([np.ones_like(t), t]).T
b0, b1 = np.linalg.lstsq(A, np.array(RATE), rcond=None)[0]
TREND = b0 + b1 * t
FC_YEARS = [2026, 2027, 2028, 2029, 2030]
FC_TREND = [round(b0 + b1 * tt, 3) for tt in range(36, 41)]
FC_MA = round(df["MA3"].iloc[-1], 3)
LO95 = [11.901, 11.664, 11.426, 11.185, 10.941]
HI95 = [34.068, 33.934, 33.803, 33.674, 33.548]
LO80 = [15.860, 15.642, 15.423, 15.202, 14.979]
HI80 = [30.108, 29.956, 29.806, 29.657, 29.510]
GREEN = "#1e8449"

# ================= التصميم (نفس هوية التطبيق الأصلي) =================
st.set_page_config(page_title="بطالة الشباب في مصر — النسخة المختصرة",
                   page_icon="📈", layout="wide")
st.markdown("""
<style>
  #MainMenu, footer, header[data-testid="stHeader"] {visibility: hidden;}
  .stApp {background: linear-gradient(180deg,#f4f8fb 0%,#ffffff 30%);}
  html, body, [class*="css"] {font-family: 'Segoe UI', Tahoma, sans-serif;}
  .hero {background: linear-gradient(120deg,#10304a,#1a5276 55%,#2471a3);
         border-radius: 22px; padding: 34px 30px; color: #fff; text-align: center;
         box-shadow: 0 12px 30px rgba(16,48,74,.25); margin-bottom: 18px;}
  .hero h1 {font-size: 30px; margin: 4px 0 8px 0; line-height: 1.5;}
  .hero p {opacity: .92; margin: 2px 0; font-size: 16px;}
  .card {background: #fff; border: 1px solid #e3edf5; border-radius: 16px;
         padding: 18px 20px; box-shadow: 0 4px 14px rgba(16,48,74,.06); margin-bottom: 14px;}
  .card h3 {color: #1a5276; margin-top: 0;}
  .say {background: #eafaf1; border-right: 5px solid #1e8449; border-radius: 10px;
        padding: 12px 16px; margin-top: 8px; direction: rtl; text-align: right;}
  .rtl {direction: rtl; text-align: right;}
  div[data-testid="stMetric"] {background:#fff; border:1px solid #e3edf5; border-radius:14px;
        padding:10px; box-shadow: 0 4px 14px rgba(16,48,74,.06);}
  section[data-testid="stSidebar"] {background: #10304a;}
  section[data-testid="stSidebar"] * {color: #eaf2f8 !important;}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
  <div style="font-size:15px;opacity:.85">Helwan National University — BIAS L4</div>
  <h1>بطالة الشباب في مصر عبر الزمن<br>Time Series Analysis (1991–2025) — النسخة المختصرة</h1>
  <p>Mounir Mohamed Maged Soliman — ID: 974234062</p>
  <p>د. هند عبدالغفار عوده &nbsp;|&nbsp; م. نورهان جاسر الأمير</p>
  <p style="font-size:13px;opacity:.8">المصدر: البنك الدولي (WDI) عبر FRED — ‏35 مشاهدة سنوية</p>
</div>
""", unsafe_allow_html=True)

page = st.sidebar.radio("اذهب إلى:", [
    "🏠 المشروع ببساطة", "📊 البيانات بالأرقام", "🖼️ الرسومات", "✅ الخلاصة"])
st.sidebar.markdown("---")
st.sidebar.markdown("**أهم 3 أرقام:**")
st.sidebar.markdown("- المتوسط: **26.31%**")
st.sidebar.markdown("- القمة: **34.44% (2012)**")
st.sidebar.markdown("- القاع: **16.34% (2022)**")

# ================= الرسومات =================
def base_ax(figsize=(9.6, 4.4)):
    fig, ax = plt.subplots(figsize=figsize)
    ax.grid(alpha=.3); ax.set_xlabel("Year"); ax.set_ylabel("Rate (%)")
    ax.set_xticks(YEARS); ax.set_xticklabels(YEARS, rotation=60, fontsize=7)
    ax.set_ylim(9, 42)
    return fig, ax

def label_points(ax, xs, ys, fmt="{:.1f}", dy=7):
    for i, (a, b) in enumerate(zip(xs, ys)):
        ax.annotate(fmt.format(b), (a, b), textcoords="offset points",
                    xytext=(0, dy if i % 2 == 0 else -13), ha="center", fontsize=6.4)

def fig1():
    fig, ax = base_ax()
    ax.plot(YEARS, RATE, color="blue", lw=2, marker="o", ms=3.5, label="Original Data")
    label_points(ax, YEARS, RATE)
    ax.legend(loc="lower left", frameon=False); fig.tight_layout(); return fig

def fig2():
    fig, ax = base_ax()
    ax.plot(YEARS, RATE, color="blue", lw=1.6, label="Original Data")
    ax.plot(YEARS, df["MA3"], color="red", lw=2.2, label="3-Year Moving Average")
    for a, b in zip(YEARS, df["MA3"]):
        if not np.isnan(b):
            ax.annotate(f"{b:.1f}", (a, b), textcoords="offset points", xytext=(0, 7),
                        ha="center", fontsize=6.4, color="red")
    ax.legend(loc="lower left", frameon=False); fig.tight_layout(); return fig

def fig3():
    fig, ax = plt.subplots(figsize=(9.6, 4.4))
    d = df["Difference"].iloc[1:]
    ax.plot(YEARS[1:], d, color=GREEN, lw=2, marker="o", ms=3.5)
    ax.axhline(0, color="gray", ls="--"); ax.grid(alpha=.3)
    ax.set_ylabel("Change (percentage points)"); ax.set_xlabel("Year")
    ax.set_xticks(YEARS); ax.set_xticklabels(YEARS, rotation=60, fontsize=7)
    for i, (a, b) in enumerate(zip(YEARS[1:], d)):
        ax.annotate(f"{b:+.1f}", (a, b), textcoords="offset points",
                    xytext=(0, 7 if b >= 0 else -13), ha="center", fontsize=6.4)
    fig.tight_layout(); return fig

def fig4():
    fig, ax = base_ax()
    ax.plot(YEARS, RATE, color="blue", lw=1.6, label="Original Data")
    label_points(ax, YEARS, RATE)
    ax.plot(YEARS, TREND, color="red", lw=2.2, label="Linear Trend")
    ax.legend(loc="lower left", frameon=False); fig.tight_layout(); return fig

def fig5():
    fig, ax = plt.subplots(figsize=(9.6, 4.6))
    ax.plot(YEARS, RATE, color="blue", lw=2, label="Original Data")
    ax.fill_between(FC_YEARS, LO95, HI95, color="gray", alpha=.22, label="95% interval")
    ax.fill_between(FC_YEARS, LO80, HI80, color="gray", alpha=.42, label="80% interval")
    ax.plot(FC_YEARS, FC_TREND, color="blue", lw=2.4, marker="o", ms=4.5)
    for a, b in zip(FC_YEARS, FC_TREND):
        ax.annotate(f"{b:.2f}", (a, b), textcoords="offset points", xytext=(0, 9),
                    ha="center", fontsize=9, fontweight="bold")
    ax.set_ylim(0, 45); ax.grid(alpha=.3); ax.legend(loc="lower left", frameon=False)
    ax.set_xticks(list(YEARS) + FC_YEARS)
    ax.set_xticklabels(list(YEARS) + FC_YEARS, rotation=60, fontsize=7)
    ax.set_ylabel("Rate (%)"); ax.set_xlabel("Year"); fig.tight_layout(); return fig

def fig6():
    fig, ax = plt.subplots(figsize=(9.6, 4.6))
    ax.plot(YEARS, RATE, color="blue", lw=2, label="Original Data")
    ax.plot(FC_YEARS, FC_TREND, color="blue", lw=2.2, marker="o", ms=4.5, label="Linear Trend Forecast")
    ax.plot(FC_YEARS, [FC_MA] * 5, color="red", lw=2.2, marker="s", ms=4.5, label="Moving Average Forecast")
    for a, b in zip(FC_YEARS, FC_TREND):
        ax.annotate(f"{b:.2f}", (a, b), textcoords="offset points", xytext=(0, 9),
                    ha="center", fontsize=8.5, fontweight="bold")
    for a in FC_YEARS:
        ax.annotate(f"{FC_MA:.2f}", (a, FC_MA), textcoords="offset points", xytext=(0, -15),
                    ha="center", fontsize=8.5, fontweight="bold", color="red")
    ax.set_ylim(9, 42); ax.grid(alpha=.3); ax.legend(loc="lower left", frameon=False)
    ax.set_xticks(list(YEARS) + FC_YEARS)
    ax.set_xticklabels(list(YEARS) + FC_YEARS, rotation=60, fontsize=7)
    ax.set_ylabel("Rate (%)"); ax.set_xlabel("Year"); fig.tight_layout(); return fig

# ================= الصفحات (نفس ترتيب الباوربوينت المختصر) =================
if page == "🏠 المشروع ببساطة":
    st.markdown('<div class="card rtl"><h3>المشروع ببساطة</h3>'
                '• الموضوع: نسبة بطالة الشباب (15–24 سنة) في مصر، 1991–2025.<br>'
                '• البيانات: 35 مشاهدة سنوية — البنك الدولي (WDI) عبر FRED.<br>'
                '• الطرق: Time Plot، المتوسط المتحرك (3 سنوات)، الـ Backshift والفرق الأول، الاتجاه الخطي.<br>'
                '• الهدف: نفهم حركة السلسلة ونتنبأ بـ 2026–2030.</div>',
                unsafe_allow_html=True)
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("متوسط البطالة", "26.31%")
    c2.metric("أعلى سنة", "34.44%", "2012")
    c3.metric("أقل سنة", "16.34%", "2022")
    c4.metric("الاتجاه العام", "−0.185", "نقطة كل سنة")
    st.pyplot(fig1())

elif page == "📊 البيانات بالأرقام":
    c1, c2 = st.columns(2)
    c1.metric("المتوسط Mean", "26.31%")
    c2.metric("الوسيط Median", "26.25%")
    c3, c4 = st.columns(2)
    c3.metric("الأعلى Maximum", "34.439%", "2012")
    c4.metric("الأقل Minimum", "16.342%", "2022")
    st.markdown('<div class="card rtl"><h3>أكبر تغيرات</h3>'
                '• أكبر طلعة: ‎+5.507 سنة 1993.<br>'
                '• أكبر نزلة: ‎−6.392 سنة 2018.<br>'
                '• رابط المصدر: fred.stlouisfed.org/series/SLUEM1524ZSEGY</div>',
                unsafe_allow_html=True)
    st.dataframe(df[["Year", "Rate"]].rename(columns={"Rate": "Youth Unemployment (%)"}),
                 use_container_width=True, height=420)

elif page == "🖼️ الرسومات":
    items = [
        ("Time Plot — السلسلة الزمنية", fig1(),
         "طالعة نازلة على السنين: القمة 2012 (‏34.439%)، والنزول الكبير حصل بعد 2017."),
        ("Moving Average — المتوسط المتحرك", fig2(),
         "الخط الأحمر بيشيل الزجزاج: هضبة عالية لحد 2017 تقريبًا، وبعدين نزول واضح لحد 17.579."),
        ("First Difference — الفرق الأول", fig3(),
         "التغير سنة بسنة: أكبر نزلة ‎−6.392 في 2018، وأكبر طلعة ‎+5.507 في 1993."),
        ("Linear Trend — الاتجاه الخطي", fig4(),
         "‏Ŷ = 29.642 − 0.185 t — اتجاه نازل ضعيف (‏R² = 0.122، و‏p = 0.0393)."),
        ("Forecast — التنبؤ 2026–2030", fig5(),
         "تنبؤ الاتجاه: 22.98% في 2026 نازلة لـ 22.24% في 2030 — وبفواصل تنبؤ واسعة."),
        ("Forecast Comparison — مقارنة التنبؤ", fig6(),
         "الاتجاه ≈ 22–23% قصاد المتوسط المتحرك 17.58% — المتوسط المتحرك أقرب للمستوى الحالي."),
    ]
    for title_, fig_, say in items:
        st.markdown(f'<div class="card"><h3>{title_}</h3></div>', unsafe_allow_html=True)
        st.pyplot(fig_)
        st.markdown(f'<div class="say">🎤 <b>الخلاصة:</b> {say}</div>', unsafe_allow_html=True)

elif page == "✅ الخلاصة":
    st.markdown('<div class="card rtl"><h3>الخلاصة</h3>'
                '• متوسط بطالة الشباب 1991–2025: ‏26.31% — القمة 34.439% في 2012، ونزول حاد بعد 2017.<br>'
                '• اتجاه نازل ضعيف لكن معنوي، وأغلب الحركة دورية وعشوائية.<br>'
                '• التنبؤ 2026–2030: الاتجاه من 22.98% لـ 22.24%، والمتوسط المتحرك ثابت عند 17.58%.<br>'
                '• للتنبؤ قصير المدى، المتوسط المتحرك هو الأنسب للسلسلة دي.</div>',
                unsafe_allow_html=True)
    st.dataframe(pd.DataFrame({"Year": FC_YEARS, "Linear Trend": FC_TREND,
                                 "Moving Average": [FC_MA] * 5}),
                 use_container_width=True)
    st.pyplot(fig6())
