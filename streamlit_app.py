import streamlit as st

st.set_page_config(
    page_title="MOBA巅峰挑战赛 2026",
    page_icon="🎮",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# 全局样式（超级大按钮 + 居中 + 呼吸光效 + 悬浮放大）
st.markdown("""
    <style>
        section[data-testid="stSidebar"] {display: none !important;}
        .main {
            background: linear-gradient(135deg, #0f0c29, #302b63, #24243e);
            color: white;
        }
        h1, h2 {
            color: #c084fc !important;
            text-shadow: 0 0 25px #7c3aed;
            text-align: center;
        }
        p {
            color: #e0e0ff;
            text-align: center;
        }
        .hero-container {
            text-align: center;
            margin: 120px auto;
        }
        
        /* 修改按钮样式 - 更大更醒目 */
        div[data-testid="stButton"] button {
            background: linear-gradient(45deg, #7c3aed, #c084fc) !important;
            color: white !important;
            font-size: 3.5rem !important;  /* 增大字体 */
            font-weight: bold !important;
            padding: 40px 120px !important;  /* 增大内边距 */
            border-radius: 100px !important;  /* 增大圆角 */
            box-shadow: 0 0 80px rgba(124,58,237,0.9), 0 0 140px rgba(124,58,237,0.5) !important;
            transition: all 0.6s ease !important;
            width: auto !important;
            min-width: 400px !important;  /* 最小宽度 */
            height: auto !important;
            line-height: normal !important;
            margin: 0 auto !important;
            display: inline-block !important;
            border: 2px solid rgba(255,255,255,0.3) !important;
            animation: breathe 4s infinite;
            letter-spacing: 4px !important;  /* 字间距 */
        }
        
        div[data-testid="stButton"] button:hover {
            transform: scale(1.1) !important;
            box-shadow: 0 0 120px rgba(124,58,237,1), 0 0 200px rgba(124,58,237,0.7) !important;
            border: 2px solid white !important;
            animation: none;
        }
        
        /* 按钮容器居中 */
        div[data-testid="stButton"] {
            display: flex !important;
            justify-content: center !important;
            margin: 50px 0 !important;
        }
        
        @keyframes breathe {
            0%, 100% { box-shadow: 0 0 80px rgba(124,58,237,0.9); }
            50% { box-shadow: 0 0 140px rgba(124,58,237,1); }
        }
        
        .sell-card {
            background: rgba(255,255,255,0.08);
            backdrop-filter: blur(12px);
            border: 1px solid rgba(124,58,237,0.3);
            border-radius: 20px;
            padding: 40px;
            text-align: center;
            box-shadow: 0 15px 40px rgba(0,0,0,0.5);
            transition: transform 0.4s ease;
        }
        .sell-card:hover {
            transform: translateY(-15px);
        }
    </style>
""", unsafe_allow_html=True)

# 海报区
st.markdown("""
    <div style="
        position: relative;
        height: 80vh;
        background: url('https://images.unsplash.com/photo-1542751371-adc38448a05e?auto=format&fit=crop&q=80') center/cover no-repeat;
        border-radius: 0 0 40px 40px;
        overflow: hidden;
        box-shadow: 0 25px 70px rgba(0,0,0,0.8);
    ">
        <div style="
            position: absolute;
            inset: 0;
            background: linear-gradient(to bottom, rgba(0,0,0,0.5), rgba(15,12,41,0.9));
            display: flex;
            flex-direction: column;
            justify-content: center;
            align-items: center;
            text-align: center;
            padding: 0 15%;
        ">
            <h1 style="font-size: 6.5rem; margin: 0;">MOBA巅峰挑战赛 2026</h1>
            <h2 style="font-size: 3.2rem; margin: 30px 0;">王者荣耀 + 英雄联盟 双联赛巅峰对决</h2>
            <p style="font-size: 2.2rem; max-width: 1100px; margin: 0 0 60px;">
                2026.4.18-19 | 北京大学电竞馆<br>
                邀请KPL/LPL明星选手 + 独家周边 + 黄金近距离无干扰观赛
            </p>
        </div>
    </div>
""", unsafe_allow_html=True)

# 超级大居中按钮
st.markdown('<div class="hero-container">', unsafe_allow_html=True)
if st.button("立即购票 🎟️", key="hero_buy", type="primary"):
    st.switch_page("pages/1_购票.py")
st.markdown('</div>', unsafe_allow_html=True)

# 卖点卡片
st.markdown("<br><br><br>", unsafe_allow_html=True)
cols = st.columns(3)

sell_points = [
    ("⭐ 明星阵容", "KPL/LPL顶级选手 + 主播亲临见面会、合影互动"),
    ("🎁 独家福利", "签名周边、限定礼盒、抽奖、见面会优先"),
    ("🎮 极致体验", "黄金近距离座位 + 大屏高清 + 无广告无干扰")
]

for col, (title, desc) in zip(cols, sell_points):
    with col:
        st.markdown(f"""
            <div class="sell-card">
                <h3>{title}</h3>
                <p>{desc}</p>
            </div>
        """, unsafe_allow_html=True)