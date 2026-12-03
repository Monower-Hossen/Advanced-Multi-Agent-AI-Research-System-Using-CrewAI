
import sys
from pathlib import Path

import streamlit as st
from dotenv import load_dotenv

# Project configuration
ROOT_DIR = Path(__file__).resolve().parent
SRC_DIR = ROOT_DIR / "src"

sys.path.insert(0, str(SRC_DIR))

load_dotenv(ROOT_DIR / ".env")

from multi_research.crew import MultiResearchCrew


# Page configuration
st.set_page_config(
    page_title="ResearchAI | Multi-Agent Research",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Custom CSS
st.markdown("""
<style>
    .main-title {
        font-size: 2.5rem;
        font-weight: 800;
        margin-bottom: 0;
    }

    .subtitle {
        color: #808495;
        font-size: 1rem;
        margin-bottom: 25px;
    }

    .agent-card {
        padding: 18px;
        border: 1px solid rgba(128,128,128,0.25);
        border-radius: 12px;
        margin-bottom: 10px;
    }

    .stButton button {
        border-radius: 9px;
        font-weight: 600;
        min-height: 45px;
    }
</style>
""", unsafe_allow_html=True)


# Session state
if "report" not in st.session_state:
    st.session_state.report = ""

if "topic" not in st.session_state:
    st.session_state.topic = ""

if "running" not in st.session_state:
    st.session_state.running = False


# Sidebar
with st.sidebar:
    st.title("🧠 ResearchAI")
    st.caption("Multi-Agent Intelligence Platform")

    st.divider()

    st.subheader("AI Agents")

    agents = [
        ("🔍", "Research Analyst", "Information gathering"),
        ("🛡️", "Fact Checker", "Fact verification"),
        ("⚙️", "Technical Analyst", "Technical analysis"),
        ("📝", "Report Writer", "Final report generation"),
    ]

    for icon, name, description in agents:
        st.markdown(
            f"""
            <div class="agent-card">
                <strong>{icon} {name}</strong><br>
                <small>{description}</small>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.divider()
    st.caption("Powered by CrewAI")


# Main interface
st.markdown(
    '<div class="main-title">AI Research Assistant</div>',
    unsafe_allow_html=True,
)

st.markdown(
    '<div class="subtitle">'
    'Generate comprehensive research reports using '
    'four specialized AI agents.'
    '</div>',
    unsafe_allow_html=True,
)


# Research input
st.subheader("Start New Research")

topic = st.text_area(
    "Research Topic",
    placeholder=(
        "Example: The Future of Agentic AI, "
        "Multi-Agent Systems and Real-World Applications"
    ),
    height=110,
)

col1, col2 = st.columns([1, 4])

with col1:
    start_research = st.button(
        "🚀 Start Research",
        type="primary",
        use_container_width=True,
    )

with col2:
    clear = st.button(
        "Clear Report",
        use_container_width=True,
    )

if clear:
    st.session_state.report = ""
    st.session_state.topic = ""
    st.rerun()


# Execute CrewAI
if start_research:

    if not topic.strip():
        st.warning("Please enter a research topic.")

    else:
        st.session_state.report = ""
        st.session_state.topic = topic.strip()

        try:
            with st.spinner(
                "AI Agents are collaborating. Please wait..."
            ):
                progress = st.progress(0)

                status = st.empty()

                status.info(
                    "🔍 Research Analyst is preparing research..."
                )

                progress.progress(10)

                # Initialize Crew
                research_crew = MultiResearchCrew().crew()

                progress.progress(20)

                status.info(
                    "🤖 All four AI agents are executing tasks..."
                )

                # Run Crew
                result = research_crew.kickoff(
                    inputs={"topic": topic.strip()}
                )

                progress.progress(100)

                status.success(
                    "Research completed successfully!"
                )

                # Extract final output
                report = getattr(result, "raw", None)

                if not report:
                    report = str(result)

                st.session_state.report = report

                # Save report
                output_dir = ROOT_DIR / "output"
                output_dir.mkdir(
                    parents=True,
                    exist_ok=True,
                )

                report_path = (
                    output_dir / "research_report.md"
                )

                report_path.write_text(
                    report,
                    encoding="utf-8",
                )

                st.success(
                    f"Report saved: {report_path}"
                )

        except Exception as error:
            st.error(
                f"Research execution failed: {error}"
            )


# Report section
if st.session_state.report:

    st.divider()

    st.subheader("📄 Research Report")

    st.caption(
        f"Topic: {st.session_state.topic}"
    )

    tab1, tab2 = st.tabs(
        ["📖 Report Preview", "📝 Markdown Source"]
    )

    with tab1:
        st.markdown(
            st.session_state.report
        )

    with tab2:
        st.code(
            st.session_state.report,
            language="markdown",
        )

    st.download_button(
        label="⬇️ Download Research Report",
        data=st.session_state.report,
        file_name="research_report.md",
        mime="text/markdown",
        type="primary",
    )

else:
    st.info(
        "Enter a research topic and click Start Research "
        "to generate your report."
    )

st.divider()

st.caption(
    "ResearchAI | Built with Streamlit and CrewAI"
)
