"""
Streamlit web application for Voice Response System.
"""
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime
import time
import os
from main import VoiceResponseSystem

# Page configuration
st.set_page_config(
    page_title="Do you want to buy? say yes or no",
    page_icon="🎤",
    layout="wide"
)

# Custom CSS
st.markdown("""
    <style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        text-align: center;
        color: #1f77b4;
        margin-bottom: 2rem;
    }
    .result-box {
        padding: 1rem;
        border-radius: 0.5rem;
        border: 2px solid #1f77b4;
        margin: 1rem 0;
    }
    .metric-label {
        font-size: 0.9rem;
        color: #666;
    }
    </style>
""", unsafe_allow_html=True)

# Initialize session state
if 'system' not in st.session_state:
    st.session_state.system = VoiceResponseSystem()
if 'recordings' not in st.session_state:
    st.session_state.recordings = []

def initialize_system():
    """Initialize the voice response system."""
    if 'system' not in st.session_state:
        st.session_state.system = VoiceResponseSystem()
    return st.session_state.system

def record_and_classify(duration=2):
    """Record audio and classify."""
    system = initialize_system()
    
    try:
        # Record audio
        audio_data = system.recorder.record(duration=duration)
        
        # Remove noise
        audio_data = system.noise_reducer.reduce_noise(
            audio_data, 
            sample_rate=system.recorder.rate
        )
        audio_data = system.noise_reducer.normalize_audio(audio_data)
        
        # Classify
        result = system.classifier.classify(
            audio_data,
            sample_rate=system.recorder.rate
        )
        
        # Extract results
        classification = result['classification']
        confidence = result['confidence']
        language = result['language']
        recognized_text = result.get('recognized_text', '')
        
        # Save audio file
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        audio_file = f"recordings/recording_{timestamp}.wav"
        os.makedirs("recordings", exist_ok=True)
        system.recorder.save_audio(audio_data, audio_file)
        
        # Store in database
        record_id = system.database.insert_response(
            classification=classification,
            confidence=confidence,
            language=language,
            audio_file=audio_file,
            notes=recognized_text
        )
        
        return {
            'success': True,
            'id': record_id,
            'classification': classification,
            'confidence': confidence,
            'language': language,
            'recognized_text': recognized_text
        }
    except Exception as e:
        return {
            'success': False,
            'error': str(e)
        }

def get_database_stats():
    """Get statistics from database."""
    system = initialize_system()
    return system.database.get_statistics()

def get_recent_responses(limit=20):
    """Get recent responses."""
    system = initialize_system()
    responses = system.database.get_all_responses()[:limit]
    
    if not responses:
        return pd.DataFrame()
    
    # Convert to DataFrame
    df = pd.DataFrame(responses, columns=[
        'ID', 'Timestamp', 'Classification', 'Confidence', 
        'Language', 'Audio File', 'Notes'
    ])
    
    # Format timestamp
    df['Timestamp'] = pd.to_datetime(df['Timestamp'])
    
    return df

def create_classification_chart():
    """Create pie chart for classifications."""
    stats = get_database_stats()
    
    if stats['total'] == 0:
        st.info("No data yet. Record some voice responses first!")
        return None
    
    labels = ['Yes', 'No', 'Unknown']
    values = [stats['yes'], stats['no'], stats['unknown']]
    colors = ['#2ca02c', '#d62728', '#ff7f0e']
    
    fig = go.Figure(data=[
        go.Pie(
            labels=labels,
            values=values,
            hole=0.4,
            marker=dict(colors=colors)
        )
    ])
    
    fig.update_layout(
        title="Classification Distribution",
        height=400
    )
    
    return fig

def create_language_chart():
    """Create bar chart for language distribution."""
    stats = get_database_stats()
    
    if stats['english'] == 0 and stats['korean'] == 0:
        return None
    
    fig = go.Figure(data=[
        go.Bar(
            x=['English', 'Korean'],
            y=[stats['english'], stats['korean']],
            marker_color=['#1f77b4', '#ff7f0e']
        )
    ])
    
    fig.update_layout(
        title="Language Distribution",
        yaxis_title="Count",
        height=300
    )
    
    return fig

def create_confidence_chart():
    """Create confidence timeline."""
    df = get_recent_responses(20)
    
    if df.empty or 'Confidence' not in df.columns:
        return None
    
    df['Confidence'] = pd.to_numeric(df['Confidence'], errors='coerce')
    df = df.dropna(subset=['Confidence'])
    
    if len(df) == 0:
        return None
    
    fig = go.Figure(data=[
        go.Scatter(
            x=df['ID'],
            y=df['Confidence'],
            mode='lines+markers',
            name='Confidence',
            line=dict(color='#9467bd', width=2),
            marker=dict(size=8)
        )
    ])
    
    fig.update_layout(
        title="Confidence Over Time",
        xaxis_title="Response ID",
        yaxis_title="Confidence (0-1)",
        yaxis=dict(range=[0, 1]),
        height=300
    )
    
    return fig

# Main App
def main():
    # Header
    st.markdown('<div class="main-header">🎤 Do you want to buy? say yes or no</div>', 
                unsafe_allow_html=True)
    
    # Initialize system
    initialize_system()
    
    # Sidebar
    with st.sidebar:
        st.header("🎛️ Controls")
        
        recording_duration = st.slider(
            "Recording Duration (seconds)",
            min_value=1,
            max_value=5,
            value=2,
            step=1
        )
        
        st.divider()
        
        # Initialize session state
        if 'recordings_list' not in st.session_state:
            st.session_state.recordings_list = []
        if 'trigger_record' not in st.session_state:
            st.session_state.trigger_record = 0
        
        # Record button
        record_button = st.button(
            "🎤 Start Recording", 
            type="primary", 
            use_container_width=True,
            key=f"record_{st.session_state.trigger_record}"
        )
        
        # Process recording when button is clicked
        if record_button:
            with st.spinner("🔴 Recording... Speak now!"):
                try:
                    result = record_and_classify(duration=recording_duration)
                    
                    if result.get('success'):
                        st.session_state.last_result = result
                        st.session_state.recordings_list.append(result)
                        st.success("✅ Recording Complete!")
                    else:
                        st.error(f"❌ Error: {result.get('error', 'Unknown error')}")
                except Exception as e:
                    st.error(f"❌ Error: {str(e)}")
                finally:
                    # Increment trigger to prevent button from staying pressed
                    st.session_state.trigger_record += 1
        
        st.divider()
        
        # Show last result
        if 'last_result' in st.session_state:
            st.subheader("Last Result")
            result = st.session_state.last_result
            st.write(f"**Classification:** {result.get('classification', 'N/A').upper()}")
            st.write(f"**Confidence:** {result.get('confidence', 0):.2%}")
            st.write(f"**Language:** {result.get('language', 'N/A').upper()}")
            if result.get('recognized_text'):
                st.write(f"**Text:** \"{result.get('recognized_text')}\"")
    
    # Main content
    stats = get_database_stats()
    
    # Metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total Responses", stats['total'])
    
    with col2:
        st.metric("Average Confidence", f"{stats['avg_confidence']:.1%}")
    
    with col3:
        st.metric("English", stats['english'])
    
    with col4:
        st.metric("Korean", stats['korean'])
    
    st.divider()
    
    # Charts
    if stats['total'] > 0:
        col1, col2 = st.columns(2)
        
        with col1:
            fig = create_classification_chart()
            if fig:
                st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            fig = create_language_chart()
            if fig:
                st.plotly_chart(fig, use_container_width=True)
        
        # Confidence over time
        fig = create_confidence_chart()
        if fig:
            st.plotly_chart(fig, use_container_width=True)
        
        st.divider()
        
        # Recent responses table
        st.subheader("📊 Recent Responses")
        df = get_recent_responses(10)
        
        if not df.empty:
            # Format DataFrame for display
            display_df = df[['ID', 'Classification', 'Confidence', 'Language', 'Timestamp']].copy()
            display_df['Confidence'] = display_df['Confidence'].apply(
                lambda x: f"{x:.2%}" if pd.notna(x) else "N/A"
            )
            display_df['Classification'] = display_df['Classification'].str.upper()
            display_df['Language'] = display_df['Language'].apply(
                lambda x: x.upper() if pd.notna(x) else "N/A"
            )
            display_df['Timestamp'] = display_df['Timestamp'].dt.strftime('%Y-%m-%d %H:%M:%S')
            
            # Color coding
            def color_classification(val):
                if val == 'YES':
                    return 'background-color: #d4edda'
                elif val == 'NO':
                    return 'background-color: #f8d7da'
                else:
                    return 'background-color: #fff3cd'
            
            styled_df = display_df.style.applymap(
                color_classification, 
                subset=['Classification']
            )
            
            st.dataframe(
                styled_df,
                use_container_width=True,
                hide_index=True
            )
            
            # Download option
            st.download_button(
                label="📥 Download as CSV",
                data=df.to_csv(index=False),
                file_name=f"voice_responses_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
                mime="text/csv"
            )
    else:
        st.info("👆 Click 'Start Recording' in the sidebar to begin!")
    
    # Footer
    st.divider()
    st.markdown(
        "<div style='text-align: center; color: #666;'>Voice Response System Dashboard</div>",
        unsafe_allow_html=True
    )

if __name__ == "__main__":
    main()

