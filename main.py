import streamlit as st
from datetime import datetime
import random

# 1. 페이지 설정 (반드시 코드 가장 첫 머리에 위치해야 합니다)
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
    if menu not in st.session_
