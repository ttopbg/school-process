"""
Streamlit Components
Các component UI tái sử dụng
"""

import streamlit as st
import pandas as pd
import io
from typing import Optional, Any, Dict


def display_dataframe(df: pd.DataFrame, title: str = None, height: int = 400):
    """
    Hiển thị DataFrame với styling đẹp
    
    Args:
        df: DataFrame cần hiển thị
        title: Tiêu đề (optional)
        height: Chiều cao của bảng
    """
    if title:
        st.subheader(title)
    
    st.dataframe(
        df,
        use_container_width=True,
        height=height
    )


def show_success_message(message: str):
    """Hiển thị success message"""
    st.markdown(
        f"""
        <div class="success-box">
            ✅ {message}
        </div>
        """,
        unsafe_allow_html=True
    )


def show_error_message(message: str):
    """Hiển thị error message"""
    st.markdown(
        f"""
        <div class="error-box">
            ❌ {message}
        </div>
        """,
        unsafe_allow_html=True
    )


def show_info_message(message: str):
    """Hiển thị info message"""
    st.markdown(
        f"""
        <div class="info-box">
            ℹ️ {message}
        </div>
        """,
        unsafe_allow_html=True
    )


def show_warning_message(message: str):
    """Hiển thị warning message"""
    st.markdown(
        f"""
        <div class="warning-box">
            ⚠️ {message}
        </div>
        """,
        unsafe_allow_html=True
    )


def create_download_button(
    data: Any,
    filename: str,
    label: str = "📥 Tải xuống",
    mime_type: str = "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
    key: str = None
):
    """
    Tạo download button cho file
    
    Args:
        data: Dữ liệu cần download (bytes hoặc DataFrame)
        filename: Tên file
        label: Label của button
        mime_type: MIME type của file
        key: Unique key cho button
    """
    # Convert DataFrame to Excel bytes if needed
    if isinstance(data, pd.DataFrame):
        buffer = io.BytesIO()
        with pd.ExcelWriter(buffer, engine='openpyxl') as writer:
            data.to_excel(writer, index=False)
        data = buffer.getvalue()
    
    st.download_button(
        label=label,
        data=data,
        file_name=filename,
        mime=mime_type,
        key=key
    )


def display_metric_card(label: str, value: Any, delta: Any = None, delta_color: str = "normal"):
    """
    Hiển thị metric card
    
    Args:
        label: Nhãn
        value: Giá trị
        delta: Thay đổi (optional)
        delta_color: Màu của delta ("normal", "inverse", "off")
    """
    st.metric(
        label=label,
        value=value,
        delta=delta,
        delta_color=delta_color
    )


def create_info_card(title: str, content: str, icon: str = "ℹ️"):
    """
    Tạo info card
    
    Args:
        title: Tiêu đề
        content: Nội dung
        icon: Icon
    """
    st.markdown(
        f"""
        <div style="
            background-color: #E3F2FD;
            border-left: 4px solid #2196F3;
            padding: 1rem;
            border-radius: 5px;
            margin: 1rem 0;
        ">
            <h4 style="margin: 0; color: #1976D2;">{icon} {title}</h4>
            <p style="margin: 0.5rem 0 0 0; color: #424242;">{content}</p>
        </div>
        """,
        unsafe_allow_html=True
    )


def create_progress_tracker(steps: list, current_step: int):
    """
    Tạo progress tracker
    
    Args:
        steps: Danh sách các bước
        current_step: Bước hiện tại (0-indexed)
    """
    cols = st.columns(len(steps))
    
    for idx, (col, step) in enumerate(zip(cols, steps)):
        with col:
            if idx < current_step:
                st.markdown(f"✅ **{step}**")
            elif idx == current_step:
                st.markdown(f"🔄 **{step}**")
            else:
                st.markdown(f"⏳ {step}")


def display_json_data(data: Dict, title: str = "JSON Data"):
    """
    Hiển thị JSON data với expander
    
    Args:
        data: Dictionary data
        title: Tiêu đề
    """
    with st.expander(f"🔍 {title}"):
        st.json(data)


def create_file_uploader(
    label: str,
    file_types: list = None,
    accept_multiple: bool = False,
    key: str = None
):
    """
    Tạo file uploader
    
    Args:
        label: Label
        file_types: Danh sách file types được chấp nhận
        accept_multiple: Cho phép upload nhiều file
        key: Unique key
    
    Returns:
        Uploaded file(s)
    """
    if file_types is None:
        file_types = ['xlsx', 'xls', 'csv']
    
    return st.file_uploader(
        label=label,
        type=file_types,
        accept_multiple_files=accept_multiple,
        key=key
    )


def create_confirmation_dialog(message: str, key: str = "confirm") -> bool:
    """
    Tạo confirmation dialog
    
    Args:
        message: Message cần confirm
        key: Unique key
    
    Returns:
        True nếu user confirm
    """
    col1, col2 = st.columns([3, 1])
    
    with col1:
        st.warning(message)
    
    with col2:
        if st.button("✅ Xác nhận", key=f"{key}_yes"):
            return True
        if st.button("❌ Hủy", key=f"{key}_no"):
            return False
    
    return False


def display_stats_cards(stats: Dict[str, Any]):
    """
    Hiển thị stats cards
    
    Args:
        stats: Dictionary chứa stats {label: value}
    """
    cols = st.columns(len(stats))
    
    for col, (label, value) in zip(cols, stats.items()):
        with col:
            st.markdown(
                f"""
                <div class="metric-card">
                    <h3 style="margin: 0; font-size: 2rem;">{value}</h3>
                    <p style="margin: 0.5rem 0 0 0; opacity: 0.9;">{label}</p>
                </div>
                """,
                unsafe_allow_html=True
            )


def create_login_form(key_prefix: str = "login"):
    """
    Tạo login form
    
    Args:
        key_prefix: Prefix cho keys
    
    Returns:
        Dict chứa form data hoặc None
    """
    with st.form(f"{key_prefix}_form"):
        st.subheader("🔐 Đăng nhập")
        
        school_name = st.text_input(
            "Tên trường",
            placeholder="Ví dụ: Trường THCS ABC",
            key=f"{key_prefix}_school"
        )
        
        admin_email = st.text_input(
            "Email Admin",
            placeholder="admin@truong.onluyen.vn",
            key=f"{key_prefix}_email"
        )
        
        password = st.text_input(
            "Mật khẩu",
            type="password",
            key=f"{key_prefix}_password"
        )
        
        drive_link = st.text_input(
            "Google Drive Link",
            placeholder="https://docs.google.com/spreadsheets/d/...",
            key=f"{key_prefix}_drive"
        )
        
        school_year = st.selectbox(
            "Năm học",
            options=[2024, 2025, 2026],
            index=1,
            key=f"{key_prefix}_year"
        )
        
        submitted = st.form_submit_button("🚀 Đăng nhập", use_container_width=True)
        
        if submitted:
            if not all([school_name, admin_email, password, drive_link]):
                show_error_message("Vui lòng điền đầy đủ thông tin!")
                return None
            
            return {
                'school_name': school_name,
                'admin_email': admin_email,
                'password': password,
                'drive_link': drive_link,
                'school_year': school_year
            }
    
    return None
