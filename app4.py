import streamlit as st

# --- 1. 페이지 기본 설정 ---
st.set_page_config(
    page_title="나의 디지털 명함",
    page_icon="🪪",
    layout="wide"
)

# --- 2. 다크 / 라이트 모드 토글 ---
mode = st.toggle("🌙 다크 모드")

if mode:
    st.markdown(
        """
        <style>
        body {
            background-color: #0E1117;
            color: #FAFAFA;
        }
        </style>
        """,
        unsafe_allow_html=True
    )

# --- 3. 사이드바: 프로필 ---
with st.sidebar:
    st.title("🧑‍💻 My Profile")
    st.image(
        "https://cdn.pixabay.com/photo/2015/10/05/22/37/blank-profile-picture-973460_1280.png",
        width=200
    )
    st.header("유민호 (Minho Yoo)")
    st.write("✨ **데이터로 세상을 해석하는 사람**")
    st.divider()
    st.write("📧 yoominho1@hansung.ac.kr")
    st.write("📍 Seoul, Korea")

    if st.button("💌 응원 메시지 보내기"):
        st.balloons()
        st.success("응원 감사합니다! 오늘도 성장 중 🚀")

# --- 4. 메인 영역 ---
st.title("👋 안녕하세요, 저의 디지털 명함입니다!")
st.caption("**슬로건:** _코드로 아이디어를 현실로 만드는 사람_ ✨")

col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("📌 About Me")
    st.write("""
    저는 새로운 기술을 배우고,  
    그것을 **직접 만들어보는 과정**을 좋아합니다.

    최근 관심사는  
    🤖 생성형 AI  
    💻 바이브 코딩  
    📊 데이터 시각화 입니다.
    """)

    st.info("💡 **MBTI**: ENFP | **취미**: 여행 ✈️, 사진 📸, 코딩 👨‍💻")

    st.subheader("📺 좋아하는 영상")
    st.video("https://www.youtube.com/watch?v=dQw4w9WgXcQ")

with col2:
    st.subheader("🔗 Links")
    st.link_button("🐙 GitHub", "https://github.com")
    st.link_button("📸 Instagram", "https://instagram.com")

    st.subheader("🎨 Skills")
    st.progress(85, text="Python 🐍")
    st.progress(70, text="Deep Learning 🧠")
    st.progress(95, text="Vibe Coding 🎧")

# --- 5. 인터랙티브 요소 ---
st.divider()
st.subheader("🌈 오늘의 기분은 어떤가요?")

mood = st.select_slider(
    "기분을 선택해주세요 🙂",
    options=["Bad 😢", "Soso 😐", "Good 🙂", "Happy 😄", "Fantastic 🤩"]
)

if "Fantastic" in mood:
    st.snow()
    st.success("오늘은 최고의 하루네요! ❄✨")
elif "Bad" in mood:
    st.warning("괜찮아요. 잠깐 쉬어가도 됩니다 ☕🎵")
