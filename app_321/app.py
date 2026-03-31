import streamlit as st

# 페이지 설정
st.set_page_config(page_title="모임 회비 관리 계산기", layout="centered")

# CSS 커스텀 (이미지와 유사한 디자인 적용)
st.markdown("""
    <style>
    .main {
        background-color: #ffffff;
    }
    div[data-testid="stMetricValue"] {
        font-size: 24px;
    }
    .stButton>button {
        width: 100%;
        border-radius: 5px;
        height: 3em;
    }
    /* Submit 버튼 주황색 */
    div.stButton > button:first-child {
        background-color: #FF7F27;
        color: white;
        border: none;
    }
    </style>
    """, unsafe_allow_html=True)

st.title("모임 회비 관리 계산기")
st.write("총 금액, 인원 수, 팁 비율을 입력하여 1인당 부담할 금액을 계산합니다.")

# 좌우 레이아웃 나누기
col1, col2 = st.columns(2)

with col1:
    st.subheader("입력 항목")
    total_bill = st.number_input("총 금액 (원)", min_value=0, value=100000, step=1000)
    num_people = st.number_input("인원 수 (명)", min_value=1, value=4, step=1)
    
    # 팁 슬라이더
    tip_percent = st.slider("팁/서비스 비율 (%)", min_value=0, max_value=20, value=10)

# 계산 로직
total_with_tip = total_bill * (1 + tip_percent / 100)
per_person = total_with_tip / num_people if num_people > 0 else 0

with col2:
    st.subheader("결과")
    # 결과 표시창 (이미지의 입력창 느낌을 위해 text_input 사용)
    st.text_input("1인당 금액 (원)", value=f"{int(per_person)}", disabled=True)
    st.text_input("팁 포함 총 금액 (원)", value=f"{int(total_with_tip)}", disabled=True)

# 하단 버튼
col_btn1, col_btn2 = st.columns(2)
with col_btn1:
    if st.button("Clear"):
        st.rerun() # 페이지 초기화

with col_btn2:
    if st.button("Submit"):
        st.success(f"계산 완료! 1인당 {int(per_person)}원입니다.")