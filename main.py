import streamlit as st
from few_shot import FewShotPosts
from post_gen import generate_post


length_options = ["Short", "Medium", "Long"]
language_options = ["English", "Hinglish"]


def main():
    st.subheader("LinkedIn Post Generator")

    col1, col2, col3 = st.columns(3)

    fs = FewShotPosts()
    tags = fs.get_tags()

    with col1:
        selected_tag = st.selectbox("Topic", tags)

    with col2:
        selected_length = st.selectbox("Length", length_options)

    with col3:
        selected_language = st.selectbox("Language", language_options)

    if st.button("Generate"):
        with st.spinner("Generating post..."):
            post = generate_post(selected_length, selected_language, selected_tag)
            st.success("Post Generated!")
            st.write(post)


if __name__ == "__main__":
    main()
