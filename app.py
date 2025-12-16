import streamlit as st
import io
import json
from scraper import fetch_facebook_profile_and_posts, fetch_instagram_profile_and_posts
from analyzer import analyze_with_llm

st.set_page_config(page_title="Social Report Generator", layout="wide")
st.title("Social Report Generator — Facebook / Instagram → TXT")
st.markdown("Введите ник Facebook и/или Instagram. Нажмите **Generate report**.")

col1, col2 = st.columns(2)
with col1:
    fb = st.text_input("Facebook username", placeholder="cristiano")
with col2:
    ig = st.text_input("Instagram username", placeholder="olegtinkov")

if st.button("Generate report"):
    if not fb.strip() and not ig.strip():
        st.error("Введите хотя бы один ник.")
    else:
        progress = st.progress(0)
        status = st.empty()

        combined_parts = []

        # Facebook
        if fb.strip():
            try:
                status.info(f"Получение данных Facebook: {fb}")
                profile, posts = fetch_facebook_profile_and_posts(fb.strip())
                if profile:
                    combined_parts.append("Facebook profile:\n" + json.dumps(profile, ensure_ascii=False, indent=2))
                if posts:
                    combined_parts.append("Facebook posts:\n" + "\n\n".join(posts[:5]))
                progress.progress(40)
            except Exception as e:
                st.warning(f"Не удалось получить данные Facebook: {e}")

        # Instagram
        if ig.strip():
            try:
                status.info(f"Получение данных Instagram: {ig}")
                profile, posts = fetch_instagram_profile_and_posts(ig.strip())
                if profile:
                    combined_parts.append("Instagram profile:\n" + json.dumps(profile, ensure_ascii=False, indent=2))
                if posts:
                    combined_parts.append("Instagram posts:\n" + "\n\n".join(posts[:5]))
                progress.progress(80)
            except Exception as e:
                st.warning(f"Не удалось получить данные Instagram: {e}")

        if not combined_parts:
            st.error("Ни один профиль не удалось загрузить.")
        else:
            combined_input = "\n\n".join(combined_parts)
            status.info("Анализ данных с помощью ИИ...")
            try:
                report = analyze_with_llm(combined_input)
                progress.progress(100)
                status.success("Отчёт готов!")

                st.subheader("Отчёт")
                st.text_area("Результат", report, height=400)

                b = io.BytesIO(report.encode("utf-8"))
                name = (ig or fb).strip()
                st.download_button(
                    "📥 Скачать отчёт (.txt)",
                    data=b,
                    file_name=f"{name}_social_report.txt",
                    mime="text/plain"
                )
            except Exception as e:
                st.error(f"Ошибка при генерации отчёта: {e}")