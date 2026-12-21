import streamlit as st

# 1. 페이지 기본 설정 (브라우저 탭 제목과 아이콘 설정)
st.set_page_config(page_title="두근두근 급식실", page_icon="🍱")

# 2. 앱 제목과 날짜 소제목 표시
st.title("🍱 두근두근 급식실")
st.subheader("12월 21일(월) 점심 메뉴")
st.write("마음에 드는 메뉴 옆의 하트 버튼을 눌러 주세요!")
st.divider()  # 화면을 깔끔하게 나누는 가로선

# 3. 오늘의 급식 메뉴 리스트 만들기
menu_list = [
    "추가밥",
    "영양닭죽",
    "돈육메추리알조림",
    "오징어초무침",
    "동치미",
    "군고구마",
    "흰우유",
]

# 4. 메뉴별 하트 수를 저장할 공간(session_state) 준비하기
# 스트림릿은 버튼을 누를 때마다 코드를 처음부터 다시 실행합니다.
# 그래서 숫자가 0으로 초기화되지 않도록 session_state에 저장해 두어야 합니다.
if "likes" not in st.session_state:
    # 처음 실행할 때만 모든 메뉴의 하트 수를 0으로 시작합니다.
    st.session_state.likes = {menu: 0 for menu in menu_list}

# 5. 버튼을 눌렀을 때 실행할 함수 만들기
# 해당 메뉴의 하트 수를 1 증가시킵니다.
def add_like(menu_name):
    st.session_state.likes[menu_name] += 1

# 6. 메뉴 목록을 한 줄씩 화면에 보여주기
for menu in menu_list:
    # 한 줄을 두 칸으로 나눕니다 (왼쪽 칸 3 : 오른쪽 칸 1 비율)
    col_menu, col_button = st.columns([3, 1])

    with col_menu:
        # 왼쪽 칸에 메뉴 이름을 글자로 표시합니다.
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
