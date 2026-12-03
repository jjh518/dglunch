import streamlit as st
from datetime import datetime
import random

# 1. 페이지 기본 설정
st.set_page_config(page_title="두근두근 급식실", page_icon="💓", layout="centered")

# ==========================================
# 2. 날마다(요일별) 달라지는 동적 배경 테마
# ==========================================
# 0: 월, 1: 화, 2: 수, 3: 목, 4: 금, 5: 토, 6: 일
weekday_themes = [
    {"day": "월요일", "bg": "linear-gradient(135deg, #FFE5E5 0%, #FFF3E0 100%)", "accent": "활기찬 한 주의 시작! 🍓"},
    {"day": "화요일", "bg": "linear-gradient(135deg, #FFFDE7 0%, #FFF8E1 100%)", "accent": "달콤하고 부드러운 화요일 🍋"},
    {"day": "수요일", "bg": "linear-gradient(135deg, #E8F5E9 0%, #F1F8E9 100%)", "accent": "상쾌한 수요일 🌿"},
    {"day": "목요일", "bg": "linear-gradient(135deg, #E1F5FE 0%, #EDE7F6 100%)", "accent": "포근하고 시원한 목요일 ❄️"},
    {"day": "금요일", "bg": "linear-gradient(135deg, #FCE4EC 0%, #F3E5F5 100%)", "accent": "신나는 불금 솜사탕 테마 🍬"},
    {"day": "토요일", "bg": "linear-gradient(135deg, #FFF3E0 0%, #FFE0B2 100%)", "accent": "여유로운 주말 오렌지 🍊"},
    {"day": "일요일", "bg": "linear-gradient(135deg, #EDE7F6 0%, #F8BBD0 100%)", "accent": "차분한 힐링 라벤더 🌸"}
]

# 현재 시스템의 요일 인덱스(0~6)를 구해서 오늘의 배경을 적용합니다.
today_index = datetime.now().weekday()
current_theme = weekday_themes[today_index]

# Streamlit 전체 앱 배경에 CSS 그라데이션 스타일 주입
bg_css = f"""
<style>
.stApp {{
    background: {current_theme['bg']};
    background-attachment: fixed;
}}
</style>
"""
st.markdown(bg_css, unsafe_allow_html=True)

# ==========================================
# 3. 하트 대량 발사 애니메이션 설정
# ==========================================
if "heart_clicked" not in st.session_state:
    st.session_state.heart_clicked = False

def on_heart_click(menu_name):
    # 클릭된 메뉴의 하트 수 증가
    st.session_state[menu_name] += 1
    # 애니메이션 활성화 플래그
    st.session_state.heart_clicked = True

# 버튼이 눌렸을 때 화면 전체에서 하트 28개가 다양한 크기와 궤적으로 날아오름
if st.session_state.heart_clicked:
    heart_icons = ["💖", "💕", "💗", "💓", "❤️", "💘", "✨"]
    
    # CSS 애니메이션: 아래에서 위로 회전하며 자연스럽게 올라가는 효과
    hearts_html = """
    <style>
    @keyframes burstUp {
        0% {
            transform: translateY(105vh) scale(0.4) rotate(0deg);
            opacity: 1;
        }
        50% {
            transform: translateY(45vh) scale(1.3) rotate(15deg);
            opacity: 0.9;
        }
        100% {
            transform: translateY(-20vh) scale(1.6) rotate(-20deg);
            opacity: 0;
        }
    }
    .burst-heart {
        position: fixed;
        bottom: -30px;
        pointer-events: none;
        z-index: 999999;
        animation-name: burstUp;
        animation-timing-function: cubic-bezier(0.25, 0.46, 0.45, 0.94);
        animation-fill-mode: forwards;
    }
    </style>
    """
    
    # 총 28개의 하트를 랜덤 위치와 타이밍으로 생성
    for i in range(28):
        icon = random.choice(heart_icons)
        left = random.randint(2, 96)        # 가로 위치 (2% ~ 96%)
        size = random.randint(24, 46)        # 글자 크기 (24px ~ 46px)
        duration = round(random.uniform(1.8, 3.2), 2)  # 날아가는 시간 (1.8초 ~ 3.2초)
        delay = round(random.uniform(0.0, 0.6), 2)     # 시작 지연 시간
        
        hearts_html += (
            f'<div class="burst-heart" '
            f'style="left: {left}%; font-size: {size}px; animation-duration: {duration}s; animation-delay: {delay}s;">'
            f'{icon}</div>'
        )
    
    st.markdown(hearts_html, unsafe_allow_html=True
