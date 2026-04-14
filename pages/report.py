import streamlit as st

PAGE_TITLE = "Report"
COPYRIGHT_TEXT = "This site is copyright Fake Company LLC Inc., 2024"
REPORT_INTRO = """
        Here is a page with a report on it.
    """
REPORT_OUTRO = """
    Look at those numbers. Amazing.
"""
COMPANY_INFO = """
        Fake Company LLC Inc. is located at 1600 Amphitheatre Parkway Mountain View, CA 94043
    """
LINKS_MD = """
        [Google](https://google.com)

        [Gemini](https://gemini.google.com)

        [Streamlit Docs](https://docs.streamlit.io/)
    """
CHART_DATA = {"data": [1, 5, 2, 6, 2, 1]}


def init_session_state() -> None:
    if "logged_in" not in st.session_state:
        st.session_state["logged_in"] = False


def login() -> None:
    st.session_state.logged_in = True


def logout() -> None:
    st.session_state.logged_in = False


def render_sidebar() -> None:
    st.sidebar.header(PAGE_TITLE)

    if st.session_state.logged_in:
        st.sidebar.success("Logged in")
        st.sidebar.button("Log out", key="logout", on_click=logout)
    else:
        st.sidebar.warning("Not logged in")
        st.sidebar.button("Log in", key="login", on_click=login)

    st.sidebar.write(COPYRIGHT_TEXT)


def render_page() -> None:
    st.markdown(f"# {PAGE_TITLE}")

    st.write(REPORT_INTRO)

    st.bar_chart(CHART_DATA)

    st.write(REPORT_OUTRO)

    with st.expander("Company Info"):
        st.write(COMPANY_INFO)

    with st.expander("Links"):
        st.markdown(LINKS_MD)


def main() -> None:
    st.set_page_config(page_title=PAGE_TITLE)
    init_session_state()
    render_sidebar()
    render_page()


if __name__ == "__main__":
    main()