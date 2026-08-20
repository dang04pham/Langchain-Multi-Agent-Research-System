"""Streamlit interface for the multi-agent research pipeline."""

import streamlit as st

from src.pipelines.pipeline import run_research_pipeline


st.set_page_config(
    page_title="Research Assistant",
    page_icon="🔎",
    layout="wide",
)

st.title("🔎 Multi-Agent Research Assistant")
st.caption("Search, read, write, and critique a research report with AI agents.")

with st.sidebar:
    st.header("About")
    st.write(
        "Enter a topic and the pipeline will search the web, review a source, "
        "draft a report, and critique it."
    )
    st.divider()
    st.caption("Required environment variables: `OPENAI_API_KEY`, `TAVILY_API_KEY`")

topic = st.text_area(
    "Research topic",
    placeholder="Example: The impact of AI on the job market in 2026",
    height=100,
)

run_clicked = st.button("Run research", type="primary", use_container_width=True)

if run_clicked:
    if not topic.strip():
        st.warning("Enter a research topic before running the pipeline.")
    else:
        try:
            with st.status("Research pipeline running…", expanded=True) as status:
                st.write("Searching for reliable sources…")
                result = run_research_pipeline(topic.strip())
                st.write("Reading the most relevant source and writing the report…")
                status.update(label="Research complete", state="complete", expanded=False)

            st.session_state["research_result"] = result
            st.session_state["research_topic"] = topic.strip()
        except Exception as exc:
            st.error("The research pipeline could not complete.")
            st.exception(exc)

if result := st.session_state.get("research_result"):
    st.divider()
    st.subheader(st.session_state["research_topic"])

    report_tab, critique_tab, sources_tab, scrape_tab = st.tabs(
        ["Report", "Critique", "Search results", "Scraped content"]
    )

    with report_tab:
        st.markdown(result.get("report", "No report was returned."))
        st.download_button(
            "Download report",
            data=result.get("report", ""),
            file_name="research-report.md",
            mime="text/markdown",
        )

    with critique_tab:
        st.markdown(result.get("feedback", "No critique was returned."))

    with sources_tab:
        st.text(result.get("search_result", "No search results were returned."))

    with scrape_tab:
        st.text(result.get("scraped_content", "No scraped content was returned."))
