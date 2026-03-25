"""
Deep Research Streamlit App
Main application file
"""
import streamlit as st
import json
from config import STREAMLIT_CONFIG, OPENAI_API_KEY
from research_engine import ResearchEngine

# Configure Streamlit page
st.set_page_config(**STREAMLIT_CONFIG)

def main():
    """Main application function"""
    
    # Header
    st.title("🔍 Deep Research Assistant")
    st.markdown("---")
    
    # Sidebar for API key configuration
    with st.sidebar:
        st.header("🔑 Configuration")

        # Resolve API key: Streamlit secrets → env var → manual input
        resolved_key = None

        # 1. Try Streamlit secrets (best for cloud deployment)
        try:
            resolved_key = st.secrets.get("OPENAI_API_KEY")
        except Exception:
            pass

        # 2. Fall back to environment variable / .env file
        if not resolved_key:
            resolved_key = OPENAI_API_KEY

        if resolved_key:
            st.session_state.api_key = resolved_key
            st.success("API Key loaded automatically")
        else:
            # 3. Manual input as last resort
            manual_key = st.text_input(
                "OpenAI API Key",
                type="password",
                help="Set OPENAI_API_KEY in your environment or .env file to skip this step"
            )
            if manual_key:
                st.success("API Key configured!")
                st.session_state.api_key = manual_key
            else:
                st.warning("No API key found. Enter one above or set OPENAI_API_KEY in your environment.")
                st.stop()
    
    # Initialize session state
    if 'research_engine' not in st.session_state:
        st.session_state.research_engine = None
    if 'current_step' not in st.session_state:
        st.session_state.current_step = 'topic_input'
    if 'questions' not in st.session_state:
        st.session_state.questions = []
    if 'answers' not in st.session_state:
        st.session_state.answers = []
    if 'goal' not in st.session_state:
        st.session_state.goal = None
    if 'queries' not in st.session_state:
        st.session_state.queries = []
    if 'research_complete' not in st.session_state:
        st.session_state.research_complete = False
    if 'final_report' not in st.session_state:
        st.session_state.final_report = None
    
    # Main content area
    if st.session_state.current_step == 'topic_input':
        show_topic_input()
    elif st.session_state.current_step == 'questions':
        show_questions()
    elif st.session_state.current_step == 'research':
        show_research_progress()
    elif st.session_state.current_step == 'report':
        show_final_report()

def show_topic_input():
    """Display topic input interface"""
    st.header("📝 Research Topic")
    st.markdown("Enter the topic you'd like to research:")
    
    topic = st.text_input(
        "Research Topic",
        placeholder="e.g., Artificial Intelligence in Healthcare",
        key="topic_input"
    )
    
    if st.button("Start Research", type="primary"):
        if topic.strip():
            try:
                # Initialize research engine with API key
                st.session_state.research_engine = ResearchEngine(api_key=st.session_state.api_key)
                
                # Start research process
                with st.spinner("Generating clarifying questions..."):
                    questions, clarify_id = st.session_state.research_engine.start_research(topic)
                    st.session_state.questions = questions
                    st.session_state.clarify_id = clarify_id
                
                st.session_state.current_step = 'questions'
                st.rerun()
                
            except Exception as e:
                st.error(f"Error starting research: {str(e)}")
        else:
            st.warning("Please enter a research topic")

def show_questions():
    """Display clarifying questions interface"""
    st.header("❓ Clarifying Questions")
    st.markdown("Please answer these questions to help refine your research:")
    
    # Display questions and collect answers
    answers = []
    for i, question in enumerate(st.session_state.questions):
        if question.strip():  # Skip empty lines
            answer = st.text_input(
                f"Question {i+1}",
                value=question,
                key=f"question_{i}",
                disabled=True
            )
            user_answer = st.text_area(
                f"Your Answer {i+1}",
                placeholder="Enter your answer here...",
                key=f"answer_{i}"
            )
            answers.append(user_answer)
    
    if st.button("Submit Answers", type="primary"):
        if all(answer.strip() for answer in answers):
            try:
                with st.spinner("Processing your answers and generating research plan..."):
                    goal, queries, goals_id = st.session_state.research_engine.process_answers(
                        st.session_state.get('topic_input', ''),
                        answers,
                        st.session_state.questions,
                        st.session_state.clarify_id
                    )
                    
                    st.session_state.goal = goal
                    st.session_state.queries = queries
                    st.session_state.goals_id = goals_id
                
                st.session_state.current_step = 'research'
                st.rerun()
                
            except Exception as e:
                st.error(f"Error processing answers: {str(e)}")
        else:
            st.warning("Please answer all questions")

def show_research_progress():
    """Display research progress interface"""
    st.header("🔬 Research in Progress")
    
    # Display research goal
    st.subheader("Research Goal")
    st.info(st.session_state.goal)
    
    # Display planned queries
    st.subheader("Planned Search Queries")
    for i, query in enumerate(st.session_state.queries):
        st.write(f"{i+1}. {query}")
    
    # Start research button
    if st.button("Start Research", type="primary"):
        try:
            with st.spinner("Conducting research..."):
                # Create progress bar
                progress_bar = st.progress(0)
                status_text = st.empty()
                
                # Conduct research
                success, message = st.session_state.research_engine.conduct_research()
                
                if success:
                    status_text.text("Research completed! Generating report...")
                    progress_bar.progress(100)
                    
                    # Generate final report
                    final_report = st.session_state.research_engine.generate_report()
                    st.session_state.final_report = final_report
                    st.session_state.research_complete = True
                    
                    st.session_state.current_step = 'report'
                    st.rerun()
                else:
                    st.warning(f"Research incomplete: {message}")
                    # Still show what we have
                    if st.session_state.research_engine.collected_data:
                        final_report = st.session_state.research_engine.generate_report()
                        st.session_state.final_report = final_report
                        st.session_state.research_complete = True
                        st.session_state.current_step = 'report'
                        st.rerun()
                
        except Exception as e:
            st.error(f"Error during research: {str(e)}")

def show_final_report():
    """Display final research report"""
    st.header("📊 Research Report")
    
    if st.session_state.final_report:
        # Display the report
        st.markdown(st.session_state.final_report)
        
        # Research summary
        with st.expander("Research Summary"):
            summary = st.session_state.research_engine.get_research_summary()
            st.json(summary)
        
        # Download options
        col1, col2 = st.columns(2)
        
        with col1:
            if st.button("Download Report (TXT)"):
                st.download_button(
                    label="Click to download",
                    data=st.session_state.final_report,
                    file_name="research_report.txt",
                    mime="text/plain"
                )
        
        with col2:
            if st.button("Download Summary (JSON)"):
                summary = st.session_state.research_engine.get_research_summary()
                st.download_button(
                    label="Click to download",
                    data=json.dumps(summary, indent=2),
                    file_name="research_summary.json",
                    mime="application/json"
                )
        
        # Start new research
        if st.button("Start New Research", type="primary"):
            # Reset session state
            for key in ['research_engine', 'current_step', 'questions', 'answers', 
                       'goal', 'queries', 'research_complete', 'final_report']:
                if key in st.session_state:
                    del st.session_state[key]
            st.rerun()

if __name__ == "__main__":
    main()
