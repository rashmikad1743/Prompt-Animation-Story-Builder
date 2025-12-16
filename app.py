import streamlit as st
from groq_engine import generate_animation_story

st.set_page_config(page_title="Prompt to Animation Story Builder", layout="centered")

st.title("🎬 Prompt → Animation Story Builder")
st.write("Generate structured animation scenes using AI")

user_prompt = st.text_area(
    "Enter your story prompt:",
    placeholder="A robot discovers a hidden city in the future...",
    height=150
)

if st.button("Generate Animation Story"):
    if not user_prompt.strip():
        st.warning("Please enter a prompt")
    else:
        with st.spinner("Generating animation story..."):
            result = generate_animation_story(user_prompt)

        if "error" in result:
            st.error("JSON Parse Error ❌")
            st.text(result["raw_output"])
        else:
            st.success("Animation Story Generated ✅")

            st.subheader("📌 Title")
            st.write(result["title"])

            st.subheader("🎞 Scenes")
            for scene in result["scenes"]:
                st.markdown(f"### Scene {scene['scene_number']}")
                st.write(f"**Description:** {scene['description']}")
                st.write(f"**Camera:** {scene['camera']}")
                st.write(f"**Style:** {scene['animation_style']}")
