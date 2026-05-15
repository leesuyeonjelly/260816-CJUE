import streamlit as st

st.set_page_config(page_title="자기소개", page_icon="✨")

st.markdown(
    "<style>\n"
    "body { background-color: #e8f4ff; }\n"
    ".stApp { background-color: #e8f4ff; }\n"
    ".card { background: white; border-radius: 18px; padding: 24px; margin-bottom: 20px; box-shadow: 0 10px 30px rgba(0, 0, 0, 0.08); }\n"
    ".section-title { font-size: 24px; margin-bottom: 12px; }\n"
    ".small-text { color: #64748b; }\n"
    "</style>",
    unsafe_allow_html=True,
)

st.markdown("# 🌈 나의 소개 페이지")
st.markdown("<div class='small-text'></div>", unsafe_allow_html=True)
st.markdown("---")

st.markdown("<div class='card'>\n"
            "<div class='section-title'>👩‍🎨 이름</div>\n"
            "<div><strong>이수연</strong></div>\n"
            "</div>", unsafe_allow_html=True)

st.markdown("<div class='card'>\n"
            "<div class='section-title'>☁️ 사진</div>\n"
            "<div>여기에 사진을 추가하세요. 예: <code>st.image('사진_경로.jpg')</code></div>\n"
            "</div>", unsafe_allow_html=True)

st.markdown("<div class='card'>\n"
            "<div class='section-title'>✨ 간단한 소개</div>\n"
            "<div>안녕하세요! 저는 청주교육대학교 미술교육학과 26학번 이수연입니다.<br>"
            "미술과 디자인에 관심이 많고, 창의적인 아이디어를 그림과 표현으로 나누는 것을 좋아합니다.<br>"
            "평소에는 다양한 색감과 형태를 탐구하며, 편안한 분위기 속에서 함께 성장하는 것을 즐깁니다.</div>\n"
            "</div>", unsafe_allow_html=True)

st.markdown("<div class='card'>\n"
            "<div class='section-title'>📚 경력 및 학력</div>\n"
            "<div>- 삼보초등학교 졸업<br>- 증평중학교 졸업<br>- 형석고등학교 졸업<br>- 청주교육대학교 재학</div>\n"
            "</div>", unsafe_allow_html=True)

st.markdown("<div class='card'>\n"
            "<div class='section-title'>🌟 기술 및 관심사</div>\n"
            "<div>- 미술 교육 및 창의적 수업 설계<br>- 그림, 색채, 일러스트레이션<br>- 교육 콘텐츠 제작과 협업 활동</div>\n"
            "</div>", unsafe_allow_html=True)

st.markdown("<div class='card'>\n"
            "<div class='section-title'>📬 연락처</div>\n"
            "<div>이메일: su10320@naver.com<br>GitHub: <a href='https://github.com/' target='_blank'>링크</a></div>\n"
            "</div>", unsafe_allow_html=True)

st.markdown("---")
st.markdown("💫 감사합니다! 여기에 더 많은 내용을 넣어 소개 페이지를 완성해 보세요.")


