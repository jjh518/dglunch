import streamlit as st

# 1. 페이지 기본 설정
st.set_page_config(page_title="두근두근 급식실", page_icon="💓", layout="centered")

# 2. 하트 클릭 시 떠오르는 애니메이션 효과 처리
# session_state에 애니메이션 작동 여부 확인
if "heart_clicked" not in st.session_state:
    st.session_state.heart_clicked = False

# 하트를 눌렀을 때 실행되는 함수
def on_heart_click(menu_name):
    st.session_state[menu_name] += 1
    # 버튼이 눌렸음을 기록하여 애니메이션을 작동시킵니다.
    st.session_state.heart_clicked = True

# 하트 버튼을 눌렀다면 화면 아래에서 위로 여러 개의 하트가 떠오르도록 CSS를 적용합니다.
if st.session_state.heart_clicked:
    hearts_html = """
    <style>
    @keyframes floatUp {
        0% {
            transform: translateY(105vh) scale(0.6);
            opacity: 1;
        }
        100% {
            transform: translateY(-20vh) scale(1.4);
            opacity: 0;
        }
    }
    .floating-heart {
        position: fixed;
        bottom: -30px;
        font-size: 32px;
        animation: floatUp 2.8s ease-out forwards;
        pointer-events: none;
        z-index: 99999;
    }
    </style>
    """
    # 화면 곳곳(left %)에서 하트들이 순차적으로 올라오도록 생성합니다.
    positions = [8, 22, 35, 50, 65, 78, 90]
    for i, pos in enumerate(positions):
        delay = i * 0.18
        hearts_html += f'<div class="floating-heart" style="left: {pos}%; animation-delay: {delay}s;">💖</div>'
    
    st.markdown(hearts_html, unsafe_allow_html=True)
    # 한 번 띄운 후 플래그를 원래대로 되돌립니다.
    st.session_state.heart_clicked = False

# 3. 메뉴 데이터 정의 (중첩 딕셔너리 활용)
# 메뉴마다 이미지 주소, 알레르기 유발 정보, 메인 메뉴 여부를 함께 관리합니다.
menu_data = {
    "친환경잡곡밥": {
        "img": "https://greatsong.github.io/screens/meal/d/c53d23e437.webp",
        "allergy": "해당 없음",
        "is_main": False
    },
    "꿀호떡": {
        "img": "https://greatsong.github.io/screens/meal/d/59b516dc57.webp",
        "allergy": "밀, 대두, 우유, 땅콩",
        "is_main": False
    },
    "설렁탕": {
        "img": "https://greatsong.github.io/screens/meal/d/5e8289afa5.webp",
        "allergy": "쇠고기, 대두, 밀",
        "is_main": True,
        "desc": "진하고 따뜻한 사골 국물로 추위를 싹 녹여줄 오늘의 든든한 메인 요리!"
    },
    "고등어무조림": {
        "img": "https://greatsong.github.io/screens/meal/d/99642e7234.webp",
        "allergy": "고등어, 대두, 밀",
        "is_main": False
    },
    "시금치나물": {
        "img": "https://greatsong.github.io/screens/meal/d/84e0a53dd7.webp",
        "allergy": "대두",
        "is_main": False
    },
    "미트볼데리야끼볶음": {
        "img": "https://greatsong.github.io/screens/meal/d/9a1ecd6e01.webp",
        "allergy": "돼지고기, 쇠고기, 닭고기, 대두, 밀, 토마토, 난류(계란)",
        "is_main": False
    },
    "배추김치": {
        "img": "https://greatsong.github.io/screens/meal/d/5c64fa15e3.webp",
        "allergy": "새우(새우젓)",
        "is_main": False
    }
}

# 4. 메뉴별 하트 수 세션 상태 초기화
for menu in menu_data.keys():
    if menu not in st.session_state:
        st.session_state[menu] = 0

# 5. 상단 화면 헤더
st.title("두근두근 급식실 💓")
st.caption("12월 3일(목) 점심 급식 식단표")

# 알레르기 주의 안내 박스
with st.expander("⚠️ 오늘의 알레르기 유발 성분 안내 (클릭하여 확인)"):
    st.write("알레르기 체질인 학생은 아래 성분을 반드시 확인 후 식사하세요!")
    for name, info in menu_data.items():
        st.write(f"- **{name}**: {info['allergy']}")

st.write("---")

# 6. 오늘의 메인 메뉴 하이라이트 카드 (설렁탕)
main_menu_name = "설렁탕"
main_info = menu_data[main_menu_name]

st.markdown("### 👑 오늘의 대표 메인 요리")
# st.container(border=True)를 이용해 테두리가 있는 강조 박스를 만듭니다.
with st.container(border=True):
    m_col1, m_col2 = st.columns([1.2, 2])
    with m_col1:
        st.image(main_info["img"], use_container_width=True)
    with m_col2:
        st.markdown(f"## **{main_menu_name}**")
        st.write(main_info.get("desc", ""))
        st.caption(f"🚨 알레르기: {main_info['allergy']}")
        # 메인 카드 안의 하트 버튼
        st.button(
            f"❤️ 메인 요리 응원하기 ({st.session_state[main_menu_name]})",
            key="main_btn",
            on_click=on_heart_click,
            args=(main_menu_name,)
        )

st.write("---")
st.subheader("📋 전체 메뉴 리스트")

# 7. 전체 메뉴 목록 및 하트 투표
for menu, info in menu_data.items():
    col1, col2, col3 = st.columns([1.2, 2.8, 1.2])
    
    # 메뉴 사진
    with col1:
        st.image(info["img"], width=75)
        
    # 메뉴 이름 및 알레르기 정보
    with col2:
        st.markdown(f"**{menu}**")
        st.caption(f"알레르기: {info['allergy']}")
        
    # 하트 버튼
    with col3:
        st.write("") # 세로 위치 맞춤용 빈 줄
        st.button(
            f"❤️ {st.session_state[menu]}",
            key=f"list_{menu}",
            on_click=on_heart_click,
            args=(menu,)
        )
