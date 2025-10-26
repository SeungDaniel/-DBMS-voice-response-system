#!/bin/bash

echo "🎤 Starting Voice Response System Web Dashboard..."
echo ""

# Check if streamlit is installed
if ! command -v streamlit &> /dev/null; then
    echo "❌ Streamlit is not installed."
    echo "Installing required packages..."
    pip install streamlit plotly pandas
fi

# Run the web app
streamlit run app.py

