import streamlit as st

from main import client, MODEL, TOOLS
from planner import create_plan
from agent import execute_plan
from runner import run_task


# =========================
# Page config
# =========================

st.set_page_config(
    page_title="Basic AI Agent",
    page_icon="🤖",
    layout="wide",
)


# =========================
# Title
# =========================

st.title("🤖 Basic AI Agent")

st.write(
    """
    A simple Plan-and-Execute AI agent built with
    DeepSeek, tool calling, web search, memory,
    and external tools.
    """
)


# =========================
# User input
# =========================

user_input = st.text_area(
    "Enter a task:",
    placeholder=(
        "Example: Search the web for LangGraph "
        "and summarize what it is."
    ),
    height=120,
)


# =========================
# Run button
# =========================

if st.button(
    "Run Agent",
    type="primary",
):

    if not user_input.strip():

        st.warning(
            "Please enter a task."
        )

    else:

        try:

            with st.spinner(
                "Agent is working..."
            ):

                result = run_task(
                    client,
                    MODEL,
                    TOOLS,
                    user_input,
                    create_plan,
                    execute_plan,
                )


            # =========================
            # Plan
            # =========================

            st.subheader("📋 Plan")

            for i, step in enumerate(
                result["plan"],
                start=1,
            ):

                st.write(
                    f"{i}. {step}"
                )


            # =========================
            # Final answer
            # =========================

            st.subheader(
                "💬 Final Answer"
            )

            st.markdown(
                result["final_answer"]
            )


            # =========================
            # Metrics
            # =========================

            st.subheader(
                "📊 Agent Metrics"
            )

            col1, col2, col3, col4 = (
                st.columns(4)
            )

            col1.metric(
                "Latency",
                f"{result['latency_seconds']:.2f}s",
            )

            col2.metric(
                "Agent Steps",
                result["step_count"],
            )

            col3.metric(
                "Tool Calls",
                result["tool_call_count"],
            )

            col4.metric(
                "Tool Errors",
                result["tool_errors"],
            )


            # =========================
            # Tools used
            # =========================

            st.subheader(
                "🛠 Tools Used"
            )

            if result["tools_used"]:

                for tool in (
                    result["tools_used"]
                ):

                    st.code(tool)

            else:

                st.write(
                    "No external tools were used."
                )


            # =========================
            # Completed steps
            # =========================

            with st.expander(
                "View execution details"
            ):

                for item in (
                    result["completed_steps"]
                ):

                    st.markdown(
                        f"**Step:** "
                        f"{item['step']}"
                    )

                    st.write(
                        item["result"]
                    )

                    st.divider()


        except Exception as error:

            st.error(
                f"Agent error: {error}"
            )