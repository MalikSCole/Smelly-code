import streamlit as st

PAGE_TITLE = "Hello"
PAGE_ICON = "👋"
WELCOME_TEXT = "# Welcome to Streamlit!"
COPYRIGHT_TEXT = "This site is copyright Fake Company LLC Inc., 2024"
DESCRIPTION_MD = """
This website has a lot of redundant code. Can you find it and create a utility file which contains the redundancies?
"""
COMPANY_INFO_TEXT = """
Fake Company LLC Inc. is located at 1600 Amphitheatre Parkway Mountain View, CA 94043
"""
LINKS_MD = """
[Google](https://google.com)

[Gemini](https://gemini.google.com)

[Streamlit Docs](https://docs.streamlit.io/)
"""


def init_session_state() -> None:
    if "logged_in" not in st.session_state:
        st.session_state["logged_in"] = False


def login() -> None:
    st.session_state.logged_in = True


def logout() -> None:
    st.session_state.logged_in = False


def render_sidebar() -> None:
    if st.session_state.logged_in:
        st.sidebar.success("Logged in")
        st.sidebar.button("Log out", key="logout", on_click=logout)
    else:
        st.sidebar.warning("Not logged in")
        st.sidebar.button("Log in", key="login", on_click=login)

    st.sidebar.write(COPYRIGHT_TEXT)


def render_page() -> None:
    st.write(WELCOME_TEXT)

    st.markdown(DESCRIPTION_MD)

    with st.expander("Company Info"):
        st.write(COMPANY_INFO_TEXT)

    with st.expander("Links"):
        st.markdown(LINKS_MD)


def main() -> None:
    st.set_page_config(
        page_title=PAGE_TITLE,
        page_icon=PAGE_ICON,
    )
    init_session_state()
    render_sidebar()
    render_page()


if __name__ == "__main__":
    main()