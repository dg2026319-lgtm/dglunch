import streamlit as st

# 1. 페이지 기본 설정 (브라우저 탭 제목과 아이콘 설정)
st.set_page_config(page_title="두근두근 급식실", page_icon="🍱")

# 2. 앱 제목과 날짜 소제목 표시
st.title("🍱 두근두근 급식실")
st.subheader("12월 21일(월) 점심 메뉴")
st.write("마음에 드는 메뉴 옆의 하트 버튼을 눌러 주세요!")
st.divider()  # 화면을 깔끔하게 나누는 가로선

# 3. 오늘의 급식 메뉴와 그림 주소를 딕셔너리(짝꿍 자료형)로 만들기
# "메뉴 이름": "그림 주소" 형태로 저장합니다.
menu_items = {
    "추가밥": "https://greatsong.github.io/screens/meal/d/ffd61b1c73.webp",
    "영양닭죽": "https://greatsong.github.io/screens/meal/d/fd51d3a46a.webp",
    "돈육메추리알조림": "https://greatsong.github.io/screens/meal/d/a83c6acd75.webp",
    "오징어초무침": "https://greatsong.github.io/screens/meal/d/800f37310d.webp",
    "동치미": "https://greatsong.github.io/screens/meal/d/79163127dc.webp",
    "군고구마": "https://greatsong.github.io/screens/meal/d/2a390e876f.webp",
    "흰우유": "https://greatsong.github.io/screens/meal/d/d09169bac5.webp",
}

# 4. 메뉴별 하트 수를 저장할 공간(session_state) 준비하기
# 스트림릿은 버튼을 누를 때마다 코드를 처음부터 다시 실행합니다.
# 그래서 숫자가 0으로 초기화되지 않도록 session_state에 저장해 두어야 합니다.
if "likes" not in st.session_state:
    # 처음 실행할 때만 모든 메뉴의 하트 수를 0으로 시작합니다.
    st.session_state.likes = {menu: 0 for menu in menu_items}

# 5. 버튼을 눌렀을 때 실행할 함수 만들기
# 해당 메뉴의 하트 수를 1 증가시킵니다.
def add_like(menu_name):
    st.session_state.likes[menu_name] += 1

# 6. 메뉴 목록을 한 줄씩 화면에 보여주기
# items()를 사용하면 메뉴 이름(menu)과 그림 주소(img_url)를 함께 꺼낼 수 있습니다.
for menu, img_url in menu_items.items():
    # 한 줄을 세 칸으로 나눕니다 (그림 1 : 메뉴 이름 2.5 : 버튼 1 비율)
    # vertical_alignment="center"로 그림, 글자, 버튼의 높이를 가운데로 맞춥니다.
    col_img, col_menu, col_button = st.columns([1, 2.5, 1], vertical_alignment="center")

    with col_img:
        # 왼쪽 칸에 메뉴 그림을 보여줍니다. (width=80은 가로 크기 80픽셀)
        st.image(img_url, width=80)

    with col_menu:
        # 가운데 칸에 메뉴 이름을 글자로 표시합니다.
        st.markdown(f"### {menu}")

    with col_button:
        # 현재 메뉴의 하트 수를 가져옵니다.
        like_count = st.session_state.likes[menu]

        # 오른쪽 칸에 하트 버튼을 만듭니다.
        # - 버튼 글자에 현재 하트 수를 함께 보여줍니다.
        # - key는 각 버튼을 구분하는 고유한 이름입니다.
        # - on_click은 버튼을 눌렀을 때 실행할 함수입니다.
        # - args는 그 함수에 넘겨줄 값(메뉴 이름)입니다.
        st.button(
            f"❤️ {like_count}",
            key=f"btn_{menu}",
            on_click=add_like,
            args=(menu,),
            use_container_width=True,
        )
