import streamlit as st
from langgraph_workflow import graph

st.set_page_config(
    page_title="AI Research Assistant",
    page_icon="🔍"
)

st.title("🔍 AI Research Assistant")

topic = st.text_input(
    "Enter Research Topic",
    key="research_topic"
)

if st.button("Generate Report"):

    if not topic.strip():
        st.warning("Please enter a research topic.")
    else:

        with st.spinner("Researching..."):

            try:

                result = graph.invoke(
                    {
                        "topic": topic
                    }
                )

                st.markdown(result["report"])

                st.download_button(
                    label="📥 Download Report",
                    data=result["report"],
                    file_name="research_report.md",
                    mime="text/markdown",
                    key="download_report"
                )

            except Exception as e:

                st.error(f"Error: {str(e)}")