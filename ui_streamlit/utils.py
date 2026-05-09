"""
Streamlit Utilities
Các hàm tiện ích cho Streamlit app
"""

import streamlit as st
from pathlib import Path
import sys

# Thêm project root vào path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from config.config_manager import get_config


def init_session_state():
    """Khởi tạo session state với các giá trị mặc định"""
    
    # Configuration
    if 'config' not in st.session_state:
        st.session_state.config = get_config()
    
    # Authentication
    if 'authenticated' not in st.session_state:
        st.session_state.authenticated = False
    
    if 'admin_email' not in st.session_state:
        st.session_state.admin_email = None
    
    if 'admin_password' not in st.session_state:
        st.session_state.admin_password = None
    
    if 'school_name' not in st.session_state:
        st.session_state.school_name = None
    
    if 'drive_link' not in st.session_state:
        st.session_state.drive_link = None
    
    # School year
    if 'current_school_year' not in st.session_state:
        st.session_state.current_school_year = 2025
    
    # API Client
    if 'api_client' not in st.session_state:
        st.session_state.api_client = None
    
    # Data storage
    if 'teachers_data' not in st.session_state:
        st.session_state.teachers_data = None
    
    if 'students_data' not in st.session_state:
        st.session_state.students_data = None
    
    # Processing state
    if 'processing' not in st.session_state:
        st.session_state.processing = False
    
    # Last operation result
    if 'last_result' not in st.session_state:
        st.session_state.last_result = None


def apply_custom_css():
    """Áp dụng custom CSS cho app"""
    st.markdown("""
        <style>
        /* Main container */
        .main {
            padding: 2rem;
        }
        
        /* Headers */
        h1 {
            color: #1976D2;
            font-weight: 600;
        }
        
        h2 {
            color: #1976D2;
            font-weight: 500;
        }
        
        h3 {
            color: #424242;
            font-weight: 500;
        }
        
        /* Cards */
        .stCard {
            border-radius: 10px;
            padding: 1.5rem;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }
        
        /* Buttons */
        .stButton>button {
            border-radius: 5px;
            font-weight: 500;
            transition: all 0.3s;
        }
        
        .stButton>button:hover {
            transform: translateY(-2px);
            box-shadow: 0 4px 8px rgba(0,0,0,0.2);
        }
        
        /* Success message */
        .success-box {
            background-color: #E8F5E9;
            border-left: 4px solid #4CAF50;
            padding: 1rem;
            border-radius: 5px;
            margin: 1rem 0;
        }
        
        /* Error message */
        .error-box {
            background-color: #FFEBEE;
            border-left: 4px solid #F44336;
            padding: 1rem;
            border-radius: 5px;
            margin: 1rem 0;
        }
        
        /* Info message */
        .info-box {
            background-color: #E3F2FD;
            border-left: 4px solid #2196F3;
            padding: 1rem;
            border-radius: 5px;
            margin: 1rem 0;
        }
        
        /* Warning message */
        .warning-box {
            background-color: #FFF3E0;
            border-left: 4px solid #FF9800;
            padding: 1rem;
            border-radius: 5px;
            margin: 1rem 0;
        }
        
        /* Metrics */
        .metric-card {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 1.5rem;
            border-radius: 10px;
            text-align: center;
            box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        }
        
        /* Sidebar */
        .css-1d391kg {
            background-color: #f8f9fa;
        }
        
        /* DataFrames */
        .dataframe {
            font-size: 0.9rem;
        }
        
        /* Progress bar */
        .stProgress > div > div > div > div {
            background-color: #1976D2;
        }
        
        /* File uploader */
        .uploadedFile {
            border: 2px dashed #1976D2;
            border-radius: 10px;
            padding: 1rem;
        }
        
        /* Tabs */
        .stTabs [data-baseweb="tab-list"] {
            gap: 2rem;
        }
        
        .stTabs [data-baseweb="tab"] {
            font-weight: 500;
            padding: 0.5rem 1rem;
        }
        
        /* Expander */
        .streamlit-expanderHeader {
            font-weight: 500;
            color: #1976D2;
        }
        </style>
    """, unsafe_allow_html=True)


def clear_session_state():
    """Xóa toàn bộ session state"""
    for key in list(st.session_state.keys()):
        del st.session_state[key]
    init_session_state()


def reset_authentication():
    """Reset authentication state"""
    st.session_state.authenticated = False
    st.session_state.admin_email = None
    st.session_state.admin_password = None
    st.session_state.school_name = None
    st.session_state.drive_link = None
    st.session_state.api_client = None
