
import streamlit as st

# ----------------------------------
# 1. 페이지 기본 설정
# ----------------------------------
st.set_page_config(
    page_title="두근두근 급식실",
    page_icon="💗",
    layout="centered"
)

# ----------------------------------
# 2. 급식 메뉴 목록
# ----------------------------------
menus = [
    "🍚 추가밥",
    "🍲 영양닭죽",
    "🥩 돈육메추리알조림",
    "🦑 오징어초무침",
    "🥬 동치미",
    "🍠 군고구마",
    "🥛 흰우유"
]

# ----------------------------------
# 3. 하트 개수 저장 공간 만들기
# ----------------------------------
# session_state를 사용하면 버튼을 눌러도
# 기존 하트 개수가 유지됩니다.

if "hearts" not in st.session_state:
    st.session_state.hearts = {
        menu: 0 for menu in menus
    }

# ----------------------------------
# 4. 제목과 날짜 표시
# ----------------------------------
st.markdown(
    """
    <h1 style="text-align: center; color: #FF6699;">
        💗 두근두근 급식실 💗
    </h1>
    """,
    unsafe_allow_html=True
)

st.markdown(
    """
    <h3 style="text-align: center; color: #888888;">
        📅 12월 21일 (월) 점심 메뉴
    </h3>
    """,
    unsafe_allow_html=True
)

st.divider()

st.markdown("### 🍴 오늘의 맛있는 급식")

# ----------------------------------
# 5. 메뉴와 하트 버튼 표시
# ----------------------------------
for i, menu in enumerate(menus):

    # 메뉴와 버튼을 같은 줄에 배치합니다.
    col1, col2 = st.columns([4, 1])

    with col1:
        st.markdown(
            f"""
            <div style="
                background-color: #FFF0F5;
                padding: 12px;
                border-radius: 12px;
                margin-bottom: 5px;
                font-size: 18px;
                color: #444444;
            ">
                {menu}
            </div>
            """,
            unsafe_allow_html=True
        )

    with col2:
        # 버튼을 누르면 해당 메뉴의 하트가 1 증가합니다.
        if st.button(
            f"❤️ {st.session_state.hearts[menu]}",
            key=f"heart_{i}",
            use_container_width=True
        ):
            st.session_state.hearts[menu] += 1
            st.rerun()

st.divider()

# ----------------------------------
# 6. 마무리 문구
# ----------------------------------
st.markdown(
    """
    <h3 style="text-align: center; color: #FF6699;">
        오늘 가장 맛있는 메뉴는 무엇인가요? 💕
    </h3>
    <p style="text-align: center; color: #999999;">
        마음에 드는 메뉴에 하트를 눌러 주세요!
    </p>
    """,
    unsafe_allow_html=True
)
