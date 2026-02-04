"""
Beautiful Streamlit Frontend for News Summarizer App
Features: Stunning loading animations, modern UI, custom styling
"""

import streamlit as st
import os
from pathlib import Path
import subprocess
import sys
from typing import Optional
import time

# Page Configuration
st.set_page_config(
    page_title="AI News Summarizer",
    page_icon="📰",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={
        'About': '### AI News Summarizer\nPowered by Ollama & LangChain'
    }
)

# Custom CSS for beautiful UI
st.markdown("""
<style>
    /* Main theme colors */
    :root {
        --primary-color: #6366f1;
        --secondary-color: #8b5cf6;
        --accent-color: #f59e0b;
        --background: #0f172a;
        --surface: #1e293b;
        --text: #f8fafc;
    }
    
    /* Hide Streamlit default elements */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    .stDeployButton {visibility: hidden;}
    
    /* Custom gradient background */
    .stApp {
        background: linear-gradient(135deg, #0f172a 0%, #1e1b4b 50%, #312e81 100%);
        min-height: 100vh;
    }
    
    /* Glassmorphism cards */
    .glass-card {
        background: rgba(255, 255, 255, 0.05);
        backdrop-filter: blur(20px);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 20px;
        padding: 2rem;
        margin: 1rem 0;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
    }
    
    /* Animated title */
    .title-animate {
        background: linear-gradient(90deg, #6366f1, #8b5cf6, #a855f7, #6366f1);
        background-size: 300% 300%;
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        animation: gradient 4s ease infinite;
        font-size: 3.5rem;
        font-weight: 800;
        text-align: center;
        margin-bottom: 0.5rem;
    }
    
    @keyframes gradient {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }
    
    /* Loading spinner */
    .loading-spinner {
        display: flex;
        justify-content: center;
        align-items: center;
        padding: 3rem;
    }
    
    .spinner {
        width: 80px;
        height: 80px;
        border: 4px solid rgba(99, 102, 241, 0.2);
        border-top: 4px solid #6366f1;
        border-radius: 50%;
        animation: spin 1s linear infinite;
    }
    
    @keyframes spin {
        0% { transform: rotate(0deg); }
        100% { transform: rotate(360deg); }
    }
    
    /* Pulse animation for loading dots */
    .pulse-dots {
        display: flex;
        justify-content: center;
        gap: 8px;
        padding: 1rem;
    }
    
    .pulse-dots span {
        width: 12px;
        height: 12px;
        background: #6366f1;
        border-radius: 50%;
        animation: pulse 1.4s ease-in-out infinite;
    }
    
    .pulse-dots span:nth-child(2) { animation-delay: 0.2s; }
    .pulse-dots span:nth-child(3) { animation-delay: 0.4s; }
    
    @keyframes pulse {
        0%, 80%, 100% { 
            transform: scale(0.6);
            opacity: 0.5;
        }
        40% { 
            transform: scale(1);
            opacity: 1;
        }
    }
    
    /* Feature cards */
    .feature-card {
        background: linear-gradient(145deg, rgba(99, 102, 241, 0.1), rgba(139, 92, 246, 0.05));
        border: 1px solid rgba(99, 102, 241, 0.3);
        border-radius: 16px;
        padding: 1.5rem;
        text-align: center;
        transition: all 0.3s ease;
    }
    
    .feature-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 10px 40px rgba(99, 102, 241, 0.2);
    }
    
    .feature-icon {
        font-size: 3rem;
        margin-bottom: 1rem;
    }
    
    /* Summary output */
    .summary-box {
        background: rgba(255, 255, 255, 0.08);
        border-radius: 16px;
        padding: 2rem;
        border-left: 4px solid #6366f1;
        margin: 1rem 0;
    }
    
    /* Button styling */
    .stButton > button {
        background: linear-gradient(135deg, #6366f1 0%, #8b5cf6 100%);
        border: none;
        border-radius: 12px;
        padding: 0.75rem 2rem;
        font-weight: 600;
        transition: all 0.3s ease;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 10px 30px rgba(99, 102, 241, 0.4);
    }
    
    /* Sidebar styling */
    [data-testid="stSidebar"] {
        background: rgba(15, 23, 42, 0.95);
        backdrop-filter: blur(20px);
    }
    
    /* Progress bar styling */
    .stProgress > div > div {
        background: linear-gradient(90deg, #6366f1, #8b5cf6);
    }
    
    /* Animations */
    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(20px); }
        to { opacity: 1; transform: translateY(0); }
    }
    
    .fade-in {
        animation: fadeIn 0.5s ease forwards;
    }
    
    /* Glowing orb */
    .orb {
        position: fixed;
        width: 400px;
        height: 400px;
        border-radius: 50%;
        filter: blur(100px);
        opacity: 0.3;
        z-index: -1;
    }
    
    .orb-1 {
        top: -200px;
        left: -200px;
        background: #6366f1;
        animation: float 6s ease-in-out infinite;
    }
    
    .orb-2 {
        bottom: -200px;
        right: -200px;
        background: #8b5cf6;
        animation: float 8s ease-in-out infinite reverse;
    }
    
    @keyframes float {
        0%, 100% { transform: translate(0, 0); }
        50% { transform: translate(30px, 30px); }
    }
</style>
""", unsafe_allow_html=True)


def find_latest_file(pattern: str) -> Optional[str]:
    """Find the most recent file matching the pattern."""
    import glob
    files = glob.glob(pattern)
    if files:
        return sorted(files)[-1]
    return None


def run_news_fetcher(query: str, num_articles: int = 20) -> tuple:
    """Run the news fetcher script and return success status and output."""
    try:
        result = subprocess.run(
            [sys.executable, "News_fetcher.py", "--query", query, "--count", str(num_articles)],
            capture_output=True,
            text=True,
            timeout=120
        )
        
        if result.returncode == 0:
            return True, result.stdout
        else:
            return False, result.stderr
    except subprocess.TimeoutExpired:
        return False, "Timeout: News fetcher took too long"
    except Exception as e:
        return False, str(e)


def run_summarizer() -> tuple:
    """Run the summarizer script and return success status and output."""
    try:
        result = subprocess.run(
            [sys.executable, "Articles_Summarizer.py"],
            capture_output=True,
            text=True,
            timeout=180
        )
        
        if result.returncode == 0:
            return True, result.stdout
        else:
            return False, result.stderr
    except subprocess.TimeoutExpired:
        return False, "Timeout: Summarizer took too long"
    except Exception as e:
        return False, str(e)


def get_latest_summary() -> Optional[str]:
    """Get the latest summary file content."""
    summary_file = find_latest_file("summary_*.txt")
    if summary_file and Path(summary_file).exists():
        return Path(summary_file).read_text(encoding='utf-8')
    return None


def main():
    """Main app function."""
    
    # Background orbs
    st.markdown("""
    <div class="orb orb-1"></div>
    <div class="orb orb-2"></div>
    """, unsafe_allow_html=True)
    
    # Sidebar
    with st.sidebar:
        st.markdown("""
        <div style="text-align: center; padding: 1rem;">
            <h2 style="color: #f8fafc;">⚙️ Settings</h2>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("### 🤖 LLM Provider")
        provider = st.selectbox(
            "Choose your model",
            ["ollama", "openai", "google"],
            index=0,
            help="Ollama runs locally for free. Others require API keys."
        )
        
        st.markdown("---")
        st.markdown("### 📁 Files")
        desc_file = find_latest_file("descriptions_*.txt")
        if desc_file:
            st.success(f"✅ Found: {Path(desc_file).name}")
        
        summary_file = find_latest_file("summary_*.txt")
        if summary_file:
            st.success(f"✅ Found: {Path(summary_file).name}")
        
        st.markdown("---")
        st.markdown("### ℹ️ About")
        st.info("This app fetches news and uses AI to create comprehensive summaries.")
    
    # Main content
    st.markdown('<div class="fade-in">', unsafe_allow_html=True)
    
    # Title
    st.markdown("""
    <div style="text-align: center; margin-bottom: 2rem;">
        <h1 class="title-animate">📰 AI News Summarizer</h1>
        <p style="color: #94a3b8; font-size: 1.2rem;">Transform hours of reading into minutes</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Feature cards
    cols = st.columns([1, 1, 1])
    features = [
        ("🔍", "Search", "Find news on any topic"),
        ("📝", "Summarize", "AI-powered summary"),
        ("⚡", "Fast", "Minutes, not hours")
    ]
    
    for col, (icon, title, desc) in zip(cols, features):
        with col:
            st.markdown(f"""
            <div class="feature-card">
                <div class="feature-icon">{icon}</div>
                <h3 style="color: #f8fafc; margin: 0.5rem 0;">{title}</h3>
                <p style="color: #94a3b8; font-size: 0.9rem;">{desc}</p>
            </div>
            """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Input section
    st.markdown("### 🔍 Search for News", unsafe_allow_html=True)
    
    col1, col2 = st.columns([3, 1])
    
    with col1:
        query = st.text_input(
            "Enter your search query",
            placeholder="e.g., Artificial Intelligence, Climate Change, SpaceX",
            label_visibility="collapsed"
        )
    
    with col2:
        num_articles = st.number_input("Number of articles", min_value=5, max_value=100, value=20)
    
    # Container for results
    results_container = st.container()
    
    # Action button
    if st.button("🚀 Fetch & Summarize", use_container_width=True):
        if not query.strip():
            st.warning("Please enter a search query")
        else:
            # Step 1: Fetch news with progress bar
            with results_container:
                st.markdown("### 📰 Fetching News...")
                progress_bar = st.progress(0)
                status_text = st.empty()
                
                progress_bar.progress(10)
                status_text.text("🔍 Searching for articles...")
                
                success, output = run_news_fetcher(query, num_articles)
                
                if success:
                    # Parse the output to get the count
                    count = 0
                    for line in output.split('\n'):
                        if 'COUNT:' in line:
                            try:
                                count = int(line.split('COUNT:')[1].strip())
                            except:
                                pass
                    
                    progress_bar.progress(100)
                    status_text.text(f"✅ Found {count} articles!")
                    st.success(f"Successfully fetched {count} article descriptions for '{query}'")
                    
                    # Step 2: Generate summary with progress
                    st.markdown("### 📝 Generating Summary...")
                    progress_bar2 = st.progress(0)
                    status_text2 = st.empty()
                    
                    progress_bar2.progress(10)
                    status_text2.text("🤖 AI is analyzing all articles...")
                    
                    # Simulate progress for better UX
                    for i in range(30, 90, 10):
                        time.sleep(0.3)
                        progress_bar2.progress(i)
                        status_text2.text(f"Processing... {i}%")
                    
                    success2, output2 = run_summarizer()
                    
                    if success2:
                        progress_bar2.progress(100)
                        status_text2.text("✅ Summary generated!")
                        
                        # Step 3: Display summary
                        summary = get_latest_summary()
                        
                        if summary:
                            st.markdown("### 📋 Comprehensive Summary")
                            st.markdown(f"""
                            <div class="summary-box fade-in">
                                <p style="color: #f8fafc; line-height: 1.8; font-size: 1.1rem;">{summary}</p>
                            </div>
                            """, unsafe_allow_html=True)
                            
                            # Download button
                            st.download_button(
                                label="💾 Download Summary",
                                data=summary,
                                file_name=f"summary_{query.replace(' ', '_')}.txt",
                                mime="text/plain",
                                use_container_width=True
                            )
                            
                            # Success celebration
                            st.balloons()
                            st.success("🎉 Complete! Your summary is ready.")
                        else:
                            st.error("Could not find generated summary.")
                    else:
                        st.error(f"Summarization failed: {output2}")
                else:
                    st.error(f"Failed to fetch news: {output}")
    
    # Show existing summary
    st.markdown("---")
    st.markdown("### 📂 Previous Summaries", unsafe_allow_html=True)
    
    summary_file = find_latest_file("summary_*.txt")
    if summary_file:
        if st.button("📖 View Latest Summary", use_container_width=True):
            summary = get_latest_summary()
            if summary:
                st.markdown(f"""
                <div class="summary-box fade-in">
                    <p style="color: #f8fafc; line-height: 1.8; font-size: 1.1rem;">{summary}</p>
                </div>
                """, unsafe_allow_html=True)
    else:
        st.info("No previous summaries found. Search for news above!")
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Footer
    st.markdown("""
    <div style="text-align: center; padding: 2rem; color: #64748b; font-size: 0.9rem;">
        <p>Made with ❤️ using Streamlit, Ollama & LangChain</p>
    </div>
    """, unsafe_allow_html=True)


if __name__ == "__main__":
    main()
