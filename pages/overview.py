import streamlit as st

PAGE_TITLE = "Overview"
COPYRIGHT_TEXT = "This site is copyright Fake Company LLC Inc., 2024"
OVERVIEW_TEXT = """Here is a page with a site overview.

This site has one main page (app) and three pages (about, overview, and report).

All of them have some redundant code that can be abstracted out to make changes easier in the future.
"""
COMPANY_INFO = """
Fake Company LLC Inc. is located at 1600 Amphitheatre Parkway Mountain View, CA 94043
"""
LINKS_MD = """
[Google](https://google.com)

[Gemini](https://gemini.google.com)

[Streamlit Docs](https://docs.streamlit.io/)
"""


def init_session_state() -> None:
    if "logged_in" not in st.session_state:
        st.session_state.logged_in = False


def login() -> None:
    st.session_state.logged_in = True


def logout() -> None:
    st.session_state.logged_in = False


def render_sidebar() -> None:
    st.sidebar.header(PAGE_TITLE)

    if st.session_state.logged_in:
        st.sidebar.success("Logged in")
        st.sidebar.button("Log out", on_click=logout)
    else:
        st.sidebar.warning("Not logged in")
        st.sidebar.button("Log in", on_click=login)

    st.sidebar.write(COPYRIGHT_TEXT)


def render_main_content() -> None:
    st.markdown(f"# {PAGE_TITLE}")
    st.markdown(OVERVIEW_TEXT)

    with st.expander("Company Info"):
        st.markdown(COMPANY_INFO)

    with st.expander("Links"):
        st.markdown(LINKS_MD)


def main() -> None:
    st.set_page_config(page_title=PAGE_TITLE)
    init_session_state()
    render_sidebar()
    render_main_content()


if __name__ == "__main__":
    main()