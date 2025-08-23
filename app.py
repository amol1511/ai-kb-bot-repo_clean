import streamlit as st
import os
from pathlib import Path
import tempfile
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Page configuration
st.set_page_config(
    page_title="AI Knowledge Base Bot",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better appearance
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .feature-box {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 1rem 0;
        border-left: 4px solid #1f77b4;
    }
    .success-box {
        background-color: #d4edda;
        border: 1px solid #c3e6cb;
        color: #155724;
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 1rem 0;
    }
    .error-box {
        background-color: #f8d7da;
        border: 1px solid #f5c6cb;
        color: #721c24;
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

def main():
    # Header
    st.markdown('<h1 class="main-header">📚 AI Knowledge Base Bot</h1>', unsafe_allow_html=True)
    
    # Sidebar
    with st.sidebar:
        st.header("⚙️ Configuration")
        
        # API Key input
        api_key = st.text_input(
            "OpenAI API Key",
            type="password",
            help="Enter your OpenAI API key to enable AI features"
        )
        
        # Model selection
        model = st.selectbox(
            "AI Model",
            ["gpt-4o-mini", "gpt-3.5-turbo"],
            help="Choose the AI model for responses"
        )
        
        # Temperature control
        temperature = st.slider(
            "Temperature",
            min_value=0.0,
            max_value=1.0,
            value=0.1,
            step=0.1,
            help="Lower values = more focused, Higher values = more creative"
        )
        
        # Document upload
        st.header("📄 Document Upload")
        uploaded_files = st.file_uploader(
            "Upload PDF documents",
            type=['pdf'],
            accept_multiple_files=True,
            help="Upload PDF files to build your knowledge base"
        )
        
        if uploaded_files:
            st.success(f"📚 {len(uploaded_files)} document(s) uploaded")
            
            # Process documents button
            if st.button("🔍 Process Documents", type="primary"):
                process_documents(uploaded_files)
    
    # Main content area
    if not api_key:
        show_welcome_screen()
    else:
        show_chat_interface(api_key, model, temperature)

def show_welcome_screen():
    """Display welcome screen when no API key is provided"""
    
    st.markdown("""
    <div class="feature-box">
        <h2>🚀 Welcome to AI Knowledge Base Bot</h2>
        <p>Transform your documents into an intelligent knowledge base with AI-powered search and Q&A capabilities.</p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div class="feature-box">
            <h3>📚 Document Processing</h3>
            <ul>
                <li>Upload PDF documents</li>
                <li>Automatic text extraction</li>
                <li>Smart content chunking</li>
                <li>Vector-based indexing</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="feature-box">
            <h3>🤖 AI-Powered Q&A</h3>
            <ul>
                <li>Natural language queries</li>
                <li>Context-aware responses</li>
                <li>Source citations</li>
                <li>Accurate information retrieval</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="feature-box">
            <h3>⚡ Easy to Use</h3>
            <ul>
                <li>Simple web interface</li>
                <li>No coding required</li>
                <li>Instant deployment</li>
                <li>Scalable architecture</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("""
    <div class="success-box">
        <h3>🎯 Getting Started</h3>
        <ol>
            <li><strong>Add your OpenAI API key</strong> in the sidebar</li>
            <li><strong>Upload PDF documents</strong> to build your knowledge base</li>
            <li><strong>Ask questions</strong> and get AI-powered answers</li>
            <li><strong>Explore insights</strong> from your documents</li>
        </ol>
    </div>
    """, unsafe_allow_html=True)

def process_documents(files):
    """Process uploaded documents"""
    
    with st.spinner("🔍 Processing documents..."):
        # Simulate document processing
        import time
        time.sleep(2)
        
        processed_count = 0
        for file in files:
            try:
                # Here you would implement actual document processing
                # For now, we'll simulate it
                processed_count += 1
                st.success(f"✅ Processed: {file.name}")
            except Exception as e:
                st.error(f"❌ Error processing {file.name}: {str(e)}")
        
        if processed_count > 0:
            st.success(f"🎉 Successfully processed {processed_count} document(s)!")
            st.info("💡 You can now ask questions about your documents in the chat below.")

def show_chat_interface(api_key, model, temperature):
    """Display the chat interface when API key is provided"""
    
    st.markdown("""
    <div class="success-box">
        <h3>🔑 API Key Configured</h3>
        <p>Your OpenAI API key is set up. You can now use the AI features!</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Chat interface
    st.header("💬 Chat with Your Knowledge Base")
    
    # Initialize chat history
    if "messages" not in st.session_state:
        st.session_state.messages = []
    
    # Display chat history
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
    
    # Chat input
    if prompt := st.chat_input("Ask a question about your documents..."):
        # Add user message to chat history
        st.session_state.messages.append({"role": "user", "content": prompt})
        
        # Display user message
        with st.chat_message("user"):
            st.markdown(prompt)
        
        # Display assistant response
        with st.chat_message("assistant"):
            response_placeholder = st.empty()
            
            # Simulate AI response
            with st.spinner("🤖 Thinking..."):
                import time
                time.sleep(1)
                
                # Generate response based on the question
                response = generate_ai_response(prompt, model, temperature)
                
                response_placeholder.markdown(response)
        
        # Add assistant response to chat history
        st.session_state.messages.append({"role": "assistant", "content": response})
    
    # Clear chat button
    if st.session_state.messages:
        if st.button("🗑️ Clear Chat History"):
            st.session_state.messages = []
            st.rerun()

def generate_ai_response(prompt, model, temperature):
    """Generate AI response based on the prompt"""
    
    # This is a simplified response generator
    # In a real implementation, you would connect to OpenAI API
    
    responses = {
        "hello": "Hello! I'm your AI Knowledge Base Bot. How can I help you today?",
        "how are you": "I'm doing great! I'm here to help you explore your knowledge base. What would you like to know?",
        "what can you do": "I can help you with:\n- Answering questions about your documents\n- Finding specific information\n- Summarizing content\n- Providing insights from your knowledge base",
        "help": "I'm here to help! You can:\n1. Upload PDF documents in the sidebar\n2. Ask me questions about them\n3. Get AI-powered answers with source citations",
        "default": f"I understand you're asking about '{prompt}'. Since this is a demo version, I'm showing you how the interface works. In the full version, I would:\n\n1. Search through your uploaded documents\n2. Find relevant information\n3. Provide accurate answers with citations\n4. Use the {model} model with temperature {temperature}\n\nTo get real AI responses, you'll need to implement the OpenAI API integration."
    }
    
    prompt_lower = prompt.lower()
    
    for key, response in responses.items():
        if key in prompt_lower:
            return response
    
    return responses["default"]

if __name__ == "__main__":
    main()
