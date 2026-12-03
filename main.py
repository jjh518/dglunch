import streamlit as st
from datetime import datetime
import random

# 1. 페이지 기본 설정 (반드시 가장 처음에 와야 합니다)
st.set_page_config(page_title="두근두근 급식실", page_icon="💓", layout="centered")

# ==========================================
# 2. 오늘 메뉴 데이터 정의
# ==========================================
menu_data = {
    "친환경잡곡밥": {
        "img": "https://greatsong.github.io/screens/meal/d/c53d23e437.webp",
        "allergy": "해당 없음"
    },
    "꿀호떡": {
        "img": "https://greatsong.github.io/screens/meal/d/59b516dc57.webp",
        "allergy": "밀, 대두, 우유, 땅콩"
    },
    "설렁탕": {
        "img": "https://greatsong.github.io/screens/meal/d/5e8289afa5.webp",
        "allergy": "쇠고기, 대두, 밀",
        "desc": "진하고 따뜻한 사골 국물로 추위를 싹 녹여줄 오늘의 든든한 메인 요리!"
    },
    "고등어무조림": {
        "img": "https://greatsong.github.io/screens/meal/d/99642e7234.webp",
        "allergy": "고등어, 대두, 밀"
    },
    "시금치나물": {
        "img": "https://greatsong.github.io/screens/meal/d/84e0a53dd7.webp",
        "allergy": "대두"
    },
    "미트볼데리야끼볶음": {
        "img": "https://greatsong.github.io/screens/meal/d/9a1ecd6e01.webp",
        "allergy": "돼지고기, 쇠고기, 닭고기, 대두, 밀, 토마토, 난류(계란)"
    },
    "배추김치": {
        "img": "https://greatsong.github.io/screens/meal/d/5c64fa15e3.webp",
        "allergy": "새우(새우젓)"
    }
}

# ==========================================
# 3. 세션 상태(session_state) 초기화
# ==========================================
# 각 메뉴별 하트 개수 초기화
for menu in menu_data.keys():
    if menu not in st.session_state:
        st.session_state[menu] = 0

# 하트 폭탄 애니메이션 실행 여부 기억하기
if "heart_clicked" not in st.session_state:
    st.session_state.heart_clicked = False

# 버튼이 눌렸을 때 실행될 함수
def on_heart_click(menu_name):
    st.session_state[menu_name] += 1
    st.session_state.heart_clicked = True

# ==========================================
# 4. 날마다(요일별) 달라지는 배경 테마
# ==========================================
weekday_themes = [
    {"day": "월요일", "bg": "linear-gradient(135deg, #FFE5E5 0%, #FFF3E0 100%)", "accent": "활기찬 한 주의 시작! 🍓"},
    {"day": "화요일", "bg": "linear-gradient(135deg, #FFFDE7 0%, #FFF8E1 100%)", "accent": "달콤하고 부드러운 화요일 🍋"},
    {"day": "수요일", "bg": "linear-gradient(135deg, #E8F5E9 0%, #F1F8E9 100%)", "accent": "상쾌한 수요일 🌿"},
    {"day": "목요일", "bg": "linear-gradient(135deg, #E1F5FE 0%, #EDE7F6 100%)", "accent": "포근하고 시원한 목요일 ❄️"},
    {"day": "금요일", "bg": "linear-gradient(135deg, #FCE4EC 0%, #F3E5F5 100%)", "accent": "신나는 불금 솜사탕 테마 🍬"},
    {"day": "토요일", "bg": "linear-gradient(135deg, #FFF3E0 0%, #FFE0B2 100%)", "accent": "여유로운 주말 오렌지 🍊"},
    {"day": "일요일", "bg": "linear-gradient(135deg, #EDE7F6 0%, #F8BBD0 100%)", "accent": "차분한 힐링 라벤더 🌸"}
]

# 오늘의 요일 계산 후 배경 적용
today_index = datetime.now().weekday()
current_theme = weekday_themes[today_index]

st.markdown(
    f"""
    <style>
    .stApp {{
        background: {current_theme['bg']};
        background-attachment: fixed;
    }}
    </style>
    """,
    unsafe_allow_html=True
)

# ==========================================
# 5. 하트 대량 발사 애니메이션
# ==========================================
if st.session_state.heart_clicked:
    heart_icons = ["💖", "💕", "💗", "💓", "❤️", "💘", "✨"]
    
    hearts_html = """
    <style>
    @keyframes burstUp {
        0% { transform: translateY(105vh) scale(0.5); opacity: 1; }
        50% { transform: translateY(50vh) scale(1.3); opacity: 0.9; }
        100% { transform: translateY(-20vh) scale(1.5); opacity: 0; }
    }
    .burst-heart {
        position: fixed;
        bottom: -20px;
        pointer-events: none;
        z-index: 999999;
        animation-name: burstUp;
        animation-fill-mode: forwards;
    }
    </style>
    """
    
    # 25개의 랜덤 하트 생성
    for _ in range(25):
        icon = random.choice(heart_icons)
        left = random.randint(3, 94)
        size = random.randint(24, 44)
        duration = round(random.uniform(1.6, 3.0), 2)
        delay = round(random.uniform(0.0, 0.5), 2)
        
        hearts_html += (
            f'<div class="burst-heart" '
            f'style="left: {left}%; font-size: {size}px; animation-duration: {duration}s; animation-delay: {delay}s;">'
            f'{icon}</div>'
        )
    
    st.markdown(hearts_html, unsafe_allow_html=True)
    # 한 번 실행 후 다시 False로 바꿔줍니다.
    st.session_state.heart_clicked = False

# ==========================================
# 6. 본문 화면 구성
# ==========================================
st.title("두근두근 급식실 💓")
st.write(f"오늘의 테마: **{current_theme['accent']}**")
st.caption("12월 3일(목) 점심 급식 식단표")

# 알레르기 안내
with st.expander("⚠️ 오늘의 알레르기 유발 성분 안내 (클릭하여 확인)"):
    st.write("알레르기 체질인 학생은 아래 성분을 반드시 확인 후 식사하세요!")
    for name, info in menu_data.items():
        st.write(f"- **{name}**: {info['allergy']}")

st.write("---")

# 오늘의 대표 메인 요리 (설렁탕)
main_menu_name = "설렁탕"
main_info = menu_data[main_menu_name]

st.markdown("### 👑 오늘의 대표 메인 요리")

# 화면을 2칸으로 나누어 배치
m_col1, m_col2 = st.columns([1.2, 2])
with m_col1:
    st.image(main_info["img"], width=180)
with m_col2:
    st.markdown(f"## **{main_menu_name}**")
    st.write(main_info.get("desc", ""))
    st.caption(f"🚨 알레르기: {main_info['allergy']}")
    st.button(
        f"❤️ 메인 요리 응원하기 ({st.session_state[main_menu_name]})",
        key="btn_main_feature",
        on_click=on_heart_click,
        args=(main_menu_name,)
    )

st.write("---")
st.subheader("📋 전체 메뉴 리스트")

# 전체 메뉴 리스트 출력
for menu, info in menu_data.items():
    col1, col2, col3 = st.columns([1.2, 2.8, 1.2])
    
    with col1:
        st.image(info["img"], width=75)
        
    with col2:
        st.markdown(f"**{menu}**")
        st.caption(f"알레르기: {info['allergy']}")
        
    with col3:
        st.write("") # 버튼 위치를 조금 아래로 내리기 위한 빈 줄
        st.button(
            f"❤️ {st.session_state[menu]}",
            key=f"btn_list_{menu}",
            on_click=on_heart_click,
            args=(menu,)
        )
