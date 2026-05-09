"""
School Process - Streamlit Web Application
Ứng dụng web xử lý dữ liệu trường học
Author: Assistant
Date: 2025-01-09
"""

import streamlit as st
import sys
from pathlib import Path

# Thêm project root vào Python path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

# Import pages
from ui_streamlit.pages import (
    page_home,
    page_local_processing,
    page_onluyen_workflow,
    page_teachers,
    page_students,
    page_settings
)

# Import utilities
from ui_streamlit.utils import init_session_state, apply_custom_css

# =============================================================================
# PAGE CONFIGURATION
# =============================================================================

st.set_page_config(
    page_title="School Process",
    page_icon="🏫",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={
        'Get Help': 'https://github.com/yourusername/school-process',
        'Report a bug': "https://github.com/yourusername/school-process/issues",
        'About': "# School Process v1.0\nỨng dụng xử lý dữ liệu trường học"
    }
)

# =============================================================================
# INITIALIZATION
# =============================================================================

# Initialize session state
init_session_state()

# Apply custom CSS
apply_custom_css()

# =============================================================================
# SIDEBAR NAVIGATION
# =============================================================================

with st.sidebar:
    st.title("🏫 School Process")
    st.markdown("---")
    
    # Navigation menu
    page = st.radio(
        "📋 Chọn chức năng",
        [
            "🏠 Trang chủ",
            "📁 Xử lý dữ liệu local",
            "🌐 OnLuyen API Workflow",
            "👨‍🏫 Danh sách Giáo viên",
            "👨‍🎓 Danh sách Học sinh",
            "⚙️ Cài đặt"
        ],
        key="navigation"
    )
    
    st.markdown("---")
    
    # Quick info
    st.markdown("### 📊 Thông tin")
    
    # Show current school year if available
    if 'current_school_year' in st.session_state:
        st.info(f"📅 Năm học: {st.session_state.current_school_year}")
    
    # Show authentication status
    if 'authenticated' in st.session_state and st.session_state.authenticated:
        st.success("✅ Đã đăng nhập")
        if 'admin_email' in st.session_state:
            st.caption(f"👤 {st.session_state.admin_email}")
    else:
        st.warning("⚠️ Chưa đăng nhập")
    
    st.markdown("---")
    
    # Footer
    st.caption("© 2025 School Process")
    st.caption("Version 1.0.0")

# =============================================================================
# MAIN CONTENT - ROUTE TO PAGES
# =============================================================================

if "Trang chủ" in page:
    page_home()
    
elif "local" in page:
    page_local_processing()
    
elif "OnLuyen" in page or "Workflow" in page:
    page_onluyen_workflow()
    
elif "Giáo viên" in page:
    page_teachers()
    
elif "Học sinh" in page:
    page_students()
    
elif "Cài đặt" in page:
    page_settings()

# =============================================================================
# FOOTER
# =============================================================================

st.markdown("---")
st.markdown(
    """
    <div style='text-align: center; color: #666; padding: 20px;'>
        <p>🏫 School Process - Ứng dụng xử lý dữ liệu trường học</p>
        <p style='font-size: 0.8em;'>Phát triển bởi Assistant | 2025</p>
    </div>
    """,
    unsafe_allow_html=True
)
