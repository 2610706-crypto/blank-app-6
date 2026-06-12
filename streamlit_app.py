import streamlit as st

# 1. 웹 페이지 제목 및 안내 메시지 설정
st.title("📚 연령대별 맞춤 도서 추천 시스템")
st.write("나이를 입력하시면 해당 연령대에 맞는 도서를 추천해 드립니다.")
st.markdown("---")

# 2. 제공된 도서 데이터 정의 (튜플 형태 유지)
baby = ('사랑해 사랑해 사랑해, 아기 새의 담요')
kids = ('어린 왕자, 마당을 나온 암탉')
teen = ('아몬드, 달러구트 꿈 백화점')
adult = ('미움받을 용기, 날개')

# 3. 스트림릿 입력 위젯 (최소 0세부터 최대 120세까지 입력 가능)
age_input = st.number_input(
    "연령대를 입력해주세요.", 
    min_value=0, 
    max_value=120, 
    value=20, 
    step=1
)

st.markdown("### 📖 추천 결과")

# 4. 기존 코드의 핵심 조건문 로직을 그대로 유지하여 화면에 출력
if age_input <= 7:
    st.success(f"**영유아 추천 도서:** {baby}")
elif 7 < age_input <= 13:
    st.success(f"**어린이 추천 도서:** {kids}")
elif 13 < age_input <= 19:
    st.success(f"**청소년 추천 도서:** {teen}")
else:
    st.success(f"**성인 추천 도서:** {adult}")