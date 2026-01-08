# Streamlit 라이브러리 임포트
import streamlit as st
import pandas as pd
import numpy as np

# 페이지 설정 - 페이지의 기본 설정을 지정합니다
st.set_page_config(
    page_title="Streamlit 요소 갤러리",  # 브라우저 탭에 표시되는 제목
    page_icon="🎈",  # 브라우저 탭의 아이콘
    layout="wide",  # 페이지 레이아웃을 넓게 설정
)

# ===== 제목 및 소개 =====
st.title("🎈 Streamlit 요소 갤러리")
st.write("이 페이지는 Streamlit의 주요 요소들과 그 사용법을 보여줍니다.")

# ===== 1. 텍스트 요소 =====
st.header("1️⃣ 텍스트 요소")

st.subheader("제목과 텍스트")
# st.title() - 가장 큰 제목 (페이지 상단에 이미 사용됨)
# st.header() - 섹션 헤더 (위에서 이미 사용됨)
# st.subheader() - 더 작은 헤더
st.subheader("이것은 부제목(subheader)입니다")

# st.write() - 가장 유연한 텍스트 표시 함수
st.write("이것은 **굵은 텍스트**와 *기울임 텍스트*를 포함한 마크다운 텍스트입니다.")

# st.text() - 순수 텍스트 (마크다운 지원 안함)
st.text("이것은 순수 텍스트입니다. 마크다운이 적용되지 않습니다.")

# st.markdown() - 마크다운 형식으로 텍스트 표시
st.markdown("""
### 마크다운 예제
- 항목 1
- 항목 2
  - 중첩된 항목
""")

# st.code() - 코드 블록 표시
st.code("""
def hello():
    return "안녕하세요!"
""", language="python")

# st.caption() - 작은 텍스트 (캡션용)
st.caption("이것은 작은 캡션 텍스트입니다.")

# ===== 2. 입력 요소 =====
st.header("2️⃣ 입력 요소 (사용자 상호작용)")

# st.text_input() - 한 줄 텍스트 입력
name = st.text_input("이름을 입력하세요:", placeholder="예: 김철수")
if name:
    st.write(f"안녕하세요, {name}님!")

# st.number_input() - 숫자 입력
age = st.number_input("나이를 입력하세요:", min_value=0, max_value=120, value=25)
st.write(f"당신의 나이는 {age}세입니다.")

# st.slider() - 슬라이더로 값 선택
volume = st.slider("음량을 조절하세요:", 0, 100, 50)
st.write(f"현재 음량: {volume}%")

# st.selectbox() - 드롭다운 메뉴 (단일 선택)
country = st.selectbox("국가를 선택하세요:", ["한국", "미국", "일본", "중국"])
st.write(f"선택된 국가: {country}")

# st.multiselect() - 다중 선택 (여러 개 선택 가능)
languages = st.multiselect(
    "사용하는 프로그래밍 언어를 선택하세요:",
    ["Python", "JavaScript", "Java", "C++", "Go", "Rust"]
)
if languages:
    st.write(f"선택된 언어: {', '.join(languages)}")

# st.radio() - 라디오 버튼 (단일 선택)
gender = st.radio("성별을 선택하세요:", ["남성", "여성", "선택 안함"])
st.write(f"선택된 성별: {gender}")

# st.checkbox() - 체크박스 (여러 개 선택 가능)
agree = st.checkbox("약관에 동의합니다")
newsletter = st.checkbox("뉴스레터 구독")
st.write(f"약관 동의: {agree}, 뉴스레터 구독: {newsletter}")

# st.button() - 버튼 (클릭 시 실행)
if st.button("버튼을 클릭하세요"):
    st.write("버튼이 클릭되었습니다! ✅")

# st.text_area() - 여러 줄 텍스트 입력
comment = st.text_area("의견을 입력해주세요:", placeholder="여기에 여러 줄의 텍스트를 입력할 수 있습니다.")
if comment:
    st.write("입력하신 의견:", comment)

# st.color_picker() - 색상 선택
color = st.color_picker("색상을 선택하세요:", "#00f900")
st.write(f"선택된 색상: {color}")

# ===== 3. 데이터 표시 요소 =====
st.header("3️⃣ 데이터 표시 요소")

# 샘플 데이터 생성
sample_data = pd.DataFrame({
    "이름": ["김철수", "이영희", "박민준", "최지은"],
    "나이": [25, 28, 32, 27],
    "직급": ["대리", "과장", "부장", "대리"],
    "급여": [35000000, 45000000, 65000000, 40000000]
})

# st.dataframe() - 대화형 데이터프레임 표시
st.subheader("데이터프레임 (정렬/필터링 가능)")
st.dataframe(sample_data, use_container_width=True)

# st.table() - 정적 테이블 (정렬/필터링 불가)
st.subheader("정적 테이블")
st.table(sample_data)

# st.metric() - 메트릭 표시 (KPI 등)
col1, col2, col3 = st.columns(3)
with col1:
    st.metric("온도", "25.4°C", "2.4°C")  # 첫 번째 값, 변화량
with col2:
    st.metric("습도", "65%", "-5%")
with col3:
    st.metric("기압", "1013.25hPa", "1.2hPa")

# st.json() - JSON 데이터 표시
st.subheader("JSON 데이터")
json_data = {
    "사용자": {
        "이름": "김철수",
        "나이": 25,
        "취미": ["독서", "영화", "게임"]
    }
}
st.json(json_data)

# ===== 4. 차트 및 시각화 =====
st.header("4️⃣ 차트 및 시각화")

# 샘플 차트 데이터
chart_data = pd.DataFrame(
    np.random.randn(20, 3),
    columns=['판매액', '방문자', '전환율']
)

# st.line_chart() - 라인 차트
st.subheader("라인 차트")
st.line_chart(chart_data)

# st.bar_chart() - 막대 그래프
st.subheader("막대 그래프")
bar_data = pd.DataFrame({
    "월": ["1월", "2월", "3월", "4월", "5월"],
    "매출": [100, 150, 120, 180, 200]
})
st.bar_chart(bar_data.set_index("월"))

# st.area_chart() - 영역 차트
st.subheader("영역 차트")
st.area_chart(chart_data)

# ===== 5. 미디어 요소 =====
st.header("5️⃣ 미디어 요소")

# st.image() - 이미지 표시
st.subheader("이미지")
# 예제 이미지 URL
image_url = "https://www.streamlit.io/images/brand/streamlit-logo-secondary-colormark-darktext.png"
st.image(image_url, caption="Streamlit 로고", width=300)

# st.audio() - 오디오 플레이어
st.subheader("오디오")
st.info("오디오 파일 URL을 사용하려면 st.audio('url')을 사용합니다.")

# st.video() - 비디오 플레이어
st.subheader("비디오")
st.info("비디오 파일 URL을 사용하려면 st.video('url')을 사용합니다.")

# ===== 6. 레이아웃 요소 =====
st.header("6️⃣ 레이아웃 요소")

# st.columns() - 열 레이아웃
st.subheader("컬럼 레이아웃")
col1, col2, col3 = st.columns(3)
with col1:
    st.write("첫 번째 컬럼")
    st.button("버튼 1")
with col2:
    st.write("두 번째 컬럼")
    st.button("버튼 2")
with col3:
    st.write("세 번째 컬럼")
    st.button("버튼 3")

# st.expander() - 확장 가능한 섹션 (아코디언)
st.subheader("확장 가능한 섹션")
with st.expander("상세 정보 보기"):
    st.write("이 섹션은 클릭하면 확장됩니다.")
    st.write("더 많은 정보가 숨겨져 있었습니다!")

# st.container() - 컨테이너 (그룹화)
st.subheader("컨테이너")
with st.container():
    st.write("이것은 컨테이너 내부의 요소입니다.")
    st.line_chart(chart_data[:5])

# st.tabs() - 탭 레이아웃
st.subheader("탭 레이아웃")
tab1, tab2, tab3 = st.tabs(["탭 1", "탭 2", "탭 3"])

with tab1:
    st.write("이것은 첫 번째 탭의 내용입니다.")
    st.bar_chart(bar_data.set_index("월"))

with tab2:
    st.write("이것은 두 번째 탭의 내용입니다.")
    st.dataframe(sample_data)

with tab3:
    st.write("이것은 세 번째 탭의 내용입니다.")
    st.json(json_data)

# ===== 7. 알림 요소 =====
st.header("7️⃣ 알림 요소")

# st.info() - 정보 메시지
st.info("이것은 정보 메시지입니다. 📌")

# st.success() - 성공 메시지
st.success("작업이 성공적으로 완료되었습니다! ✅")

# st.warning() - 경고 메시지
st.warning("주의: 이것은 경고 메시지입니다! ⚠️")

# st.error() - 에러 메시지
st.error("오류 발생! 다시 시도해주세요. ❌")

# ===== 8. 사이드바 요소 =====
st.header("8️⃣ 사이드바 요소")

# st.sidebar로 사이드바에 요소 추가
st.sidebar.title("🎛️ 사이드바")
sidebar_option = st.sidebar.radio(
    "메뉴를 선택하세요:",
    ["옵션 1", "옵션 2", "옵션 3"]
)
st.sidebar.write(f"선택된 옵션: {sidebar_option}")

# 사이드바에 슬라이더 추가
sidebar_value = st.sidebar.slider("사이드바 슬라이더:", 0, 100, 50)
st.sidebar.write(f"값: {sidebar_value}")

# ===== 페이지 하단 =====
st.divider()  # 수평선
st.markdown("---")
st.caption("이 페이지는 Streamlit의 주요 요소들을 학습하기 위한 예제입니다.")
