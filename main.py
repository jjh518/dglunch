import streamlit as st

# 1. 웹 페이지의 기본 설정 (브라우저 탭 제목과 아이콘)
st.set_page_config(
    page_title="두근두근 급식실",
    page_icon="🍱",
    layout="centered"
)

# 2. 앱 화면 맨 위에 큰 제목과 날짜 안내 표시
st.title("🍱 두근두근 급식실")
st.subheader("📅 12월 3일(목) 점심 메뉴")
st.write("마음에 드는 메뉴 옆의 하트 버튼을 눌러 응원해 주세요!")
st.divider()  # 시각적인 구분선 추가

# 3. 오늘의 급식 메뉴와 각 메뉴별 그림 주소(URL) 데이터 정의
# 리스트 안에 딕셔너리 형태로 메뉴 이름과 이미지 주소를 묶어서 관리합니다.
menu_items = [
    {
        "name": "친환경잡곡밥",
        "image": "https://greatsong.github.io/screens/meal/d/c53d23e437.webp"
    },
    {
        "name": "꿀호떡",
        "image": "https://greatsong.github.io/screens/meal/d/59b516dc57.webp"
    },
    {
        "name": "설렁탕",
        "image": "https://greatsong.github.io/screens/meal/d/5e8289afa5.webp"
    },
    {
        "name": "고등어무조림",
        "image": "https://greatsong.github.io/screens/meal/d/99642e7234.webp"
    },
    {
        "name": "시금치나물",
        "image": "https://greatsong.github.io/screens/meal/d/84e0a53dd7.webp"
    },
    {
        "name": "미트볼데리야끼볶음",
        "image": "https://greatsong.github.io/screens/meal/d/9a1ecd6e01.webp"
    },
    {
        "name": "배추김치",
        "image": "https://greatsong.github.io/screens/meal/d/5c64fa15e3.webp"
    }
]

# 4. 세션 상태(session_state) 초기화
# 버튼을 누를 때마다 코드가 처음부터 다시 실행되므로,
# 하트 개수가 초기화되지 않고 기억되도록 session_state에 저장합니다.
if "likes" not in st.session_state:
    # 각 메뉴 이름을 키(Key)로, 초기 하트 수 0을 값(Value)으로 딕셔너리 생성
    st.session_state.likes = {item["name"]: 0 for item in menu_items}

# 5. 메뉴 목록을 한 줄씩 화면에 출력 (그림 + 메뉴 이름 + 하트 버튼)
for item in menu_items:
    menu_name = item["name"]
    menu_image = item["image"]

    # 화면을 가로로 세 칸으로 나눕니다. (그림 2 : 메뉴 이름 5 : 하트 버튼 3 비율)
    # vertical_alignment="center"를 쓰면 그림, 글자, 버튼이 세로 중앙에 나란히 정렬됩니다.
    col_img, col_name, col_btn = st.columns([2, 5, 3], vertical_alignment="center")

    with col_img:
        # 왼쪽 칸에 메뉴 그림 출력 (가로 너비 80픽셀로 깔끔하게 맞춤)
        st.image(menu_image, width=80)

    with col_name:
        # 가운데 칸에 메뉴 이름을 굵은 글씨로 표시
        st.markdown(f"### {menu_name}")

    with col_btn:
        # 오른쪽 칸에 하트 버튼 배치
        current_likes = st.session_state.likes[menu_name]

        # 여러 버튼이 서로 구분되도록 각 버튼마다 고유한 key 값을 지정합니다.
        if st.button(f"❤️ {current_likes}", key=f"btn_{menu_name}", use_container_width=True):
            # 버튼을 클릭하면 해당 메뉴의 하트 수를 1 증가시킴
            st.session_state.likes[menu_name] += 1
            # 바뀐 숫자가 버튼에 즉시 반영되도록 화면을 새로고침
            st.rerun()

    # 메뉴 한 줄이 끝날 때마다 얇은 구분선 추가 (마지막 메뉴 제외)
    if item != menu_items[-1]:
        st.markdown("---")

st.divider()

# 6. 하단 안내 문구
st.caption("※ 본 앱의 하트 수는 현재 접속한 브라우저 세션 동안 유지됩니다.")
