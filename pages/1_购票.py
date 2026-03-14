import streamlit as st
import random
import time

st.title("🎟️ 购票中心")
st.image("https://images.unsplash.com/photo-1542751371-adc38448a05e?auto=format&fit=crop&q=80&w=1200", width=1200)

ticket_options = {
    "单日普通票": 99,
    "单日VIP票": 299,
    "两日通票": 178
}

selected_tickets = st.multiselect("选择票种（可多选）", options=list(ticket_options.keys()))

quantity = st.number_input("总购票数量", 1, 20, 1)

base_total = sum(ticket_options.get(t, 0) for t in selected_tickets) * quantity
early = base_total * 0.8 if st.checkbox("早鸟8折") else base_total
final_price = early * 0.9 if quantity >= 5 else early
st.metric("基础金额", f"¥{final_price:.0f}")

zones = {
    "VIP前排": {"price": 599, "color": "#ff1744", "rows": range(1, 6), "enabled": "单日VIP票" in selected_tickets or "两日通票" in selected_tickets},
    "前区": {"price": 399, "color": "#ff9100", "rows": range(6, 10), "enabled": True},
    "中区": {"price": 299, "color": "#00e676", "rows": range(10, 15), "enabled": True},
    "后区": {"price": 199, "color": "#2979ff", "rows": range(15, 21), "enabled": True}
}

enabled_zones = {k: v for k, v in zones.items() if v["enabled"]}

if not enabled_zones:
    st.warning("请先选择票种才能选座位")
else:
    if st.button(f"下一步：选座位（需选 {quantity} 张）", type="primary", use_container_width=True):
        st.session_state.show_seats = True

if 'show_seats' in st.session_state and st.session_state.show_seats:
    st.subheader("体育场式选座 - 20排 × 30座 (共600座)")

    if 'seats' not in st.session_state:
        st.session_state.seats = {}
        st.session_state.preview_seat = None
        for zone, data in enabled_zones.items():
            for r in data["rows"]:
                for c in range(30):
                    seat_id = f"{zone}-R{r}-C{c+1}"
                    rand = random.random()
                    st.session_state.seats[seat_id] = "sold" if rand < 0.35 else "available"

    if 'selected' not in st.session_state:
        st.session_state.selected = []

    left, right = st.columns([4, 1])

    with left:
        for zone, data in enabled_zones.items():
            st.markdown(f"<h3 style='color:{data['color']};'>■ {zone}（¥{data['price']}）</h3>", unsafe_allow_html=True)
            for r in data["rows"]:
                st.markdown(f"<strong>第 {r} 排</strong>", unsafe_allow_html=True)
                cols = st.columns(30)
                for c, col in enumerate(cols):
                    seat_id = f"{zone}-R{r}-C{c+1}"
                    status = st.session_state.seats.get(seat_id, "available")
                    is_sel = seat_id in st.session_state.selected
                    bg = "#2196f3" if is_sel else data["color"]
                    label = "✓" if is_sel else f"{c+1}"

                    col.markdown(f"""
                        <div style="
                            width:40px;height:40px;background:{bg};color:white;border-radius:8px;
                            text-align:center;line-height:40px;margin:2px auto;
                            transition:all 0.3s ease;cursor:pointer;box-shadow:0 4px 10px rgba(0,0,0,0.5);
                        " onmouseover="this.style.transform='scale(1.4)'; this.style.boxShadow='0 0 20px {bg}';" 
                           onmouseout="this.style.transform='scale(1)'; this.style.boxShadow='0 4px 10px rgba(0,0,0,0.5)';">
                            {label}
                        </div>
                    """, unsafe_allow_html=True)

                    def toggle(sid=seat_id):
                        if st.session_state.seats[sid] == "available":
                            if sid in st.session_state.selected:
                                st.session_state.selected.remove(sid)
                            elif len(st.session_state.selected) < quantity:
                                st.session_state.selected.append(sid)
                            st.session_state.preview_seat = sid

                    col.button(
                        "",
                        key=f"seat_{seat_id}_{r}_{c}",
                        on_click=toggle,
                        disabled=status != "available",
                        use_container_width=True,
                        type="primary" if is_sel else "secondary"
                    )

    with right:
        st.subheader("座位预览")
        if 'preview_seat' in st.session_state and st.session_state.preview_seat:
            sid = st.session_state.preview_seat
            zone = sid.split('-')[0]
            price = enabled_zones[zone]["price"]
            st.markdown(f"""
                <div style="background:#1e1e2e;padding:40px;border-radius:20px;text-align:center;font-size:1.8rem;margin-top:20px;">
                    <strong style="font-size:3rem;color:#c084fc;">{sid}</strong><br>
                    <span style="color:#ffeb3b;font-size:1.6rem;">{zone}</span><br>
                    <span style="color:#4caf50;font-weight:bold;font-size:2rem;">¥{price}</span>
                </div>
            """, unsafe_allow_html=True)
        else:
            st.info("点击左侧座位查看详情")

    selected_count = len(st.session_state.selected)
    if selected_count > 0:
        st.success(f"已选 {selected_count}/{quantity} 张：{', '.join(st.session_state.selected)}")
        if selected_count == quantity:
            if st.button("确认选座并支付", type="primary", use_container_width=True):
                with st.spinner("正在处理支付..."):
                    time.sleep(1.5)  # 模拟支付过程
                st.balloons()
                st.markdown(f"""
                    <div style="
                        background: linear-gradient(135deg, #1e8e3e, #34c759);
                        color: white;
                        padding: 80px;
                        border-radius: 40px;
                        text-align: center;
                        margin: 60px auto;
                        max-width: 1000px;
                        box-shadow: 0 0 80px rgba(52,199,89,0.8);
                    ">
                        <h1 style="font-size: 6rem; margin: 0;">🎉 支付成功！</h1>
                        <p style="font-size: 2.8rem; margin: 40px 0;">
                            订单已确认<br>
                            总价：¥{final_price:.0f}<br>
                            座位：{', '.join(st.session_state.selected)}
                        </p>
                        <p style="font-size: 1.8rem;">
                            赛事时间：2026.4.18-19 北京大学电竞馆<br>
                            电子票已发送至您的注册邮箱/手机号
                        </p>
                        <p style="font-size: 1.6rem; margin-top: 40px;">
                            感谢您的支持，期待现场见！
                        </p>
                    </div>
                """, unsafe_allow_html=True)

                # 清空所有状态
                st.session_state.selected = []
                st.session_state.show_seats = False
                st.session_state.seats = {}
                st.session_state.preview_seat = None

                if st.button("返回首页", type="secondary", use_container_width=True):
                    st.switch_page("../streamlit_app.py")

if st.button("返回首页"):
    st.switch_page("../streamlit_app.py")