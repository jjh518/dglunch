import streamlit as st

# 1. 웹 페이지의 기본 설정 (브라우저 탭 제목과 아이콘)
st.set_page_config(
    page_title="두근두근 급식실",
    page_icon="🍱",
    layout="centered"
)

# 2. 앱 화면 맨 위에 큰 제목 표시
st.title("🍱 두근두근 급식실")
st.subheader("📅 12월 3일(목) 점심 메뉴")
st.write("마음에 드는 메뉴 옆의 하트 버튼을 눌러 응원해 주세요!")
st.divider()  # 시각적인 구분선 추가

# 3. 오늘의 급식 메뉴 리스트 정의
menu_list = [
    "친환경잡곡밥",
    "꿀호떡",
    "설렁탕",
    "고등어무조림",
    "시금치나물",
    "미트볼데리야끼볶음",
    "배추김치"
]

# 4. 세션 상태(session_state) 초기화
# 스트림릿은 버튼을 누를 때마다 코드가 처음부터 다시 실행되므로,
# 좋아요(하트) 개수가 초기화되지 않고 기억되도록 session_state에 저장합니다.
if "likes" not in st.session_state:
    # 각 메뉴 이름을 키(Key)로, 초기 하트 수 0을 값(Value)으로 딕셔너리 생성
    st.session_state.likes = {menu: 0 for menu in menu_list}

# 5. 메뉴 목록을 한 줄씩 화면에 출력하고 하트 버튼 달기
for menu in menu_list:
    # 화면을 가로로 두 칸으로 나눕니다. (왼쪽 메뉴 이름 7 : 오른쪽 버튼 3 비율)
    col1, col2 = st.columns([7, 3])
    
    with col1:
        # 메뉴 이름을 굵은 글씨로 한 줄씩 표시
        st.markdown(f"### 🍽️ {menu}")
        
    with col2:
        # 현재 메뉴에 저장된 하트 수 가져오기
        current_likes = st.session_state.likes[menu]
        
        # 하트 버튼 생성 (버튼 라벨에 하트 아이콘과 현재 숫자 표시)
        # 여러 버튼이 구분되도록 각 버튼마다 고유한 key 값을 지정합니다.
        if st.button(f"❤️ {current_likes}", key=f"btn_{menu}", use_container_width=True):
            # 버튼을 클릭하면 해당 메뉴의 하트 수를 1 증가시킴
            st.session_state.likes[menu] += 1
            # 바뀐 숫자가 버튼에 즉시 반영되도록 화면을 새로고침
            st.rerun()

st.divider()

# 6. 하단 안내 문구
st.caption("※ 본 앱의 하트 수는 현재 접속한 브라우저 세션 동안 유지됩니다.")
