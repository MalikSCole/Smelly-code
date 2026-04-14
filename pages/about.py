import streamlit as st

PAGE_TITLE = "About"
COPYRIGHT_TEXT = "This site is copyright Fake Company LLC Inc., 2024"
COMPANY_INFO = """
Fake Company LLC Inc. is a fake company created in 2024 for the purposes of making a website with a lot of redundant code.

It produces nothing and has $0 a year in revenue.

Usually, companies are not called both "LLC" and "Inc." and must choose one, but this is a fake company so it has both just to be funny.

Here is a logo that I created with Gemini. It has too many "L"s.
"""
ADDRESS = "Fake Company LLC Inc. is located at 1600 Amphitheatre Parkway Mountain View, CA 94043"


def init_session_state() -> None:
    """Ensure required session state keys exist."""
    if "logged_in" not in st.session_state:
        st.session_state.logged_in = False


def login() -> None:
    """Mark the user as logged in."""
    st.session_state.logged_in = True


def logout() -> None:
    """Mark the user as logged out."""
    st.session_state.logged_in = False


def render_sidebar() -> None:
    """Render the sidebar content."""
    st.sidebar.header(PAGE_TITLE)

    if st.session_state.logged_in:
        st.sidebar.success("Logged in")
        st.sidebar.button("Log out", key="logout", on_click=logout)
    else:
        st.sidebar.warning("Not logged in")
        st.sidebar.button("Log in", key="login", on_click=login)

    st.sidebar.write(COPYRIGHT_TEXT)


def render_main_content() -> None:
    """Render the main page content."""
    st.markdown(f"# {PAGE_TITLE}")
    st.markdown(COMPANY_INFO)
    st.image("./assets/fake_company.png")

    with st.expander("Company Info"):
        st.write(ADDRESS)

    with st.expander("Links"):
        st.markdown(
            """
            [Google](https://google.com)

            [Gemini](https://gemini.google.com)

            [Streamlit Docs](https://docs.streamlit.io/)
            """
        )


def main() -> None:
    st.set_page_config(page_title=PAGE_TITLE)
    init_session_state()
    render_sidebar()
    render_main_content()


if __name__ == "__main__":
    main()