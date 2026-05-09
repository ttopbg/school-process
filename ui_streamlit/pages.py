"""
Streamlit Pages
Các trang chính của ứng dụng
"""

import streamlit as st
import pandas as pd
import io
import sys
from pathlib import Path

# Thêm project root vào path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from config.onluyen_api import OnLuyenAPIClient
from extractors import GoogleSheetsExtractor
from converters import JSONToExcelTemplateConverter
from processors.local_processor import LocalDataProcessor

from .components import (
    show_success_message,
    show_error_message,
    show_info_message,
    show_warning_message,
    create_download_button,
    display_dataframe,
    create_login_form,
    create_progress_tracker,
    display_stats_cards,
    create_file_uploader
)


def page_home():
    """Trang chủ"""
    st.title("🏫 School Process")
    st.markdown("### Ứng dụng xử lý dữ liệu trường học")
    
    st.markdown("---")
    
    # Welcome message
    st.markdown("""
    Chào mừng bạn đến với **School Process** - Ứng dụng web giúp bạn xử lý dữ liệu 
    trường học một cách nhanh chóng và hiệu quả.
    """)
    
    # Features
    st.markdown("### 🎯 Tính năng chính")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        #### 📁 Xử lý dữ liệu local
        - Đọc file Excel giáo viên và học sinh
        - Tạo file export theo template chuẩn
        - Validation dữ liệu đầu vào
        """)
        
        st.markdown("""
        #### 🌐 OnLuyen API Workflow
        - Trích xuất dữ liệu từ Google Sheets
        - Login vào OnLuyen API
        - Lấy danh sách giáo viên và học sinh
        - Tự động hóa toàn bộ quy trình
        """)
    
    with col2:
        st.markdown("""
        #### 👨‍🏫 Quản lý Giáo viên
        - Lấy danh sách giáo viên từ API
        - Xuất dữ liệu ra Excel
        - Tìm kiếm và lọc dữ liệu
        """)
        
        st.markdown("""
        #### 👨‍🎓 Quản lý Học sinh
        - Lấy danh sách học sinh từ API
        - Xuất dữ liệu ra Excel
        - Phân trang và tìm kiếm
        """)
    
    st.markdown("---")
    
    # Quick start
    st.markdown("### 🚀 Bắt đầu nhanh")
    
    st.info("""
    **Bước 1:** Chọn chức năng từ menu bên trái
    
    **Bước 2:** Làm theo hướng dẫn trên từng trang
    
    **Bước 3:** Tải xuống kết quả
    """)
    
    # Stats (if available)
    if st.session_state.authenticated:
        st.markdown("### 📊 Thống kê")
        
        stats = {}
        if st.session_state.teachers_data:
            stats["Giáo viên"] = len(st.session_state.teachers_data)
        if st.session_state.students_data:
            stats["Học sinh"] = len(st.session_state.students_data)
        
        if stats:
            display_stats_cards(stats)


def page_local_processing():
    """Trang xử lý dữ liệu local"""
    st.title("📁 Xử lý dữ liệu local")
    st.markdown("Upload file Excel để xử lý dữ liệu giáo viên và học sinh")
    
    st.markdown("---")
    
    # Instructions
    with st.expander("📖 Hướng dẫn sử dụng"):
        st.markdown("""
        1. Upload file Excel chứa dữ liệu giáo viên
        2. Upload file Excel chứa dữ liệu học sinh
        3. Click "Xử lý dữ liệu" để bắt đầu
        4. Tải xuống file kết quả
        """)
    
    # File uploaders
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("👨‍🏫 File Giáo viên")
        teacher_file = create_file_uploader(
            "Upload file giáo viên",
            key="teacher_file"
        )
        
        if teacher_file:
            show_success_message(f"Đã upload: {teacher_file.name}")
            
            # Preview
            try:
                df = pd.read_excel(teacher_file)
                st.caption(f"📊 Số dòng: {len(df)}")
                with st.expander("👁️ Xem trước dữ liệu"):
                    display_dataframe(df.head(10), height=300)
            except Exception as e:
                show_error_message(f"Lỗi đọc file: {e}")
    
    with col2:
        st.subheader("👨‍🎓 File Học sinh")
        student_file = create_file_uploader(
            "Upload file học sinh",
            key="student_file"
        )
        
        if student_file:
            show_success_message(f"Đã upload: {student_file.name}")
            
            # Preview
            try:
                df = pd.read_excel(student_file)
                st.caption(f"📊 Số dòng: {len(df)}")
                with st.expander("👁️ Xem trước dữ liệu"):
                    display_dataframe(df.head(10), height=300)
            except Exception as e:
                show_error_message(f"Lỗi đọc file: {e}")
    
    st.markdown("---")
    
    # Process button
    if st.button("🚀 Xử lý dữ liệu", type="primary", use_container_width=True):
        if not teacher_file or not student_file:
            show_error_message("Vui lòng upload đầy đủ 2 file!")
            return
        
        with st.spinner("Đang xử lý dữ liệu..."):
            try:
                # Save uploaded files to temp
                import tempfile
                import os
                
                with tempfile.TemporaryDirectory() as temp_dir:
                    # Save files
                    teacher_path = os.path.join(temp_dir, "teachers.xlsx")
                    student_path = os.path.join(temp_dir, "students.xlsx")
                    
                    with open(teacher_path, "wb") as f:
                        f.write(teacher_file.getvalue())
                    
                    with open(student_path, "wb") as f:
                        f.write(student_file.getvalue())
                    
                    # Process
                    processor = LocalDataProcessor(
                        input_folder=temp_dir,
                        temp_folder=temp_dir,
                        output_folder=temp_dir
                    )
                    
                    output_path = processor.process_local_files()
                    
                    if output_path and os.path.exists(output_path):
                        show_success_message("Xử lý dữ liệu thành công!")
                        
                        # Read output file
                        with open(output_path, "rb") as f:
                            output_data = f.read()
                        
                        # Download button
                        create_download_button(
                            data=output_data,
                            filename="SchoolProcess_Output.xlsx",
                            label="📥 Tải xuống kết quả",
                            key="download_local"
                        )
                        
                        # Show summary
                        processor.print_summary()
                    else:
                        show_error_message("Lỗi trong quá trình xử lý!")
                        
            except Exception as e:
                show_error_message(f"Lỗi xử lý: {e}")
                st.exception(e)


def page_onluyen_workflow():
    """Trang OnLuyen API Workflow"""
    st.title("🌐 OnLuyen API Workflow")
    st.markdown("Workflow tự động từ Google Sheets đến OnLuyen API")
    
    st.markdown("---")
    
    # Tabs for different workflows
    tab1, tab2 = st.tabs(["📋 Case 1: Toàn bộ dữ liệu", "📋 Case 2: Dữ liệu theo file import"])
    
    with tab1:
        _workflow_case_1()
    
    with tab2:
        _workflow_case_2()


def _workflow_case_1():
    """Workflow Case 1: Toàn bộ dữ liệu"""
    st.subheader("📋 Case 1: Lấy toàn bộ dữ liệu")
    
    st.info("""
    Workflow này sẽ:
    1. Đăng nhập vào OnLuyen API
    2. Lấy toàn bộ danh sách giáo viên
    3. Lấy toàn bộ danh sách học sinh
    4. Xuất dữ liệu ra Excel
    """)
    
    # Login form
    login_data = create_login_form(key_prefix="case1")
    
    if login_data:
        with st.spinner("Đang xử lý workflow..."):
            try:
                # Progress tracker
                steps = ["Đăng nhập", "Lấy GV", "Lấy HS", "Xuất Excel"]
                progress_container = st.empty()
                
                # Step 1: Login
                progress_container.empty()
                with progress_container.container():
                    create_progress_tracker(steps, 0)
                
                client = OnLuyenAPIClient()
                login_result = client.login(
                    username=login_data['admin_email'],
                    password=login_data['password']
                )
                
                if not login_result['success']:
                    show_error_message(f"Đăng nhập thất bại: {login_result.get('error', 'Unknown error')}")
                    return
                
                show_success_message("Đăng nhập thành công!")
                
                # Save to session state
                st.session_state.authenticated = True
                st.session_state.admin_email = login_data['admin_email']
                st.session_state.admin_password = login_data['password']
                st.session_state.school_name = login_data['school_name']
                st.session_state.current_school_year = login_data['school_year']
                st.session_state.api_client = client
                
                # Step 2: Get teachers
                progress_container.empty()
                with progress_container.container():
                    create_progress_tracker(steps, 1)
                
                teachers_result = client.get_teachers(page_size=1000)
                
                if not teachers_result['success']:
                    show_error_message(f"Lỗi lấy danh sách GV: {teachers_result.get('error')}")
                    return
                
                teachers_data = teachers_result.get('data', {}).get('data', [])
                show_success_message(f"Đã lấy {len(teachers_data)} giáo viên")
                
                # Step 3: Get students
                progress_container.empty()
                with progress_container.container():
                    create_progress_tracker(steps, 2)
                
                students_result = client.get_students(page_index=1, page_size=5000)
                
                if not students_result['success']:
                    show_error_message(f"Lỗi lấy danh sách HS: {students_result.get('error')}")
                    return
                
                students_data = students_result.get('data', {}).get('data', [])
                show_success_message(f"Đã lấy {len(students_data)} học sinh")
                
                # Step 4: Export to Excel
                progress_container.empty()
                with progress_container.container():
                    create_progress_tracker(steps, 3)
                
                # Convert to DataFrame
                teachers_df = pd.DataFrame(teachers_data)
                students_df = pd.DataFrame(students_data)
                
                # Create Excel file
                output = io.BytesIO()
                with pd.ExcelWriter(output, engine='openpyxl') as writer:
                    teachers_df.to_excel(writer, sheet_name='Teachers', index=False)
                    students_df.to_excel(writer, sheet_name='Students', index=False)
                
                output.seek(0)
                
                # Complete
                progress_container.empty()
                with progress_container.container():
                    create_progress_tracker(steps, 4)
                
                show_success_message("Hoàn thành workflow!")
                
                # Download button
                create_download_button(
                    data=output.getvalue(),
                    filename=f"{login_data['school_name']}_Full_Data.xlsx",
                    label="📥 Tải xuống kết quả",
                    key="download_case1"
                )
                
                # Show stats
                st.markdown("### 📊 Thống kê")
                display_stats_cards({
                    "Giáo viên": len(teachers_data),
                    "Học sinh": len(students_data)
                })
                
            except Exception as e:
                show_error_message(f"Lỗi workflow: {e}")
                st.exception(e)


def _workflow_case_2():
    """Workflow Case 2: Dữ liệu theo file import"""
    st.subheader("📋 Case 2: Dữ liệu theo file import")
    
    st.info("""
    Workflow này sẽ:
    1. Trích xuất dữ liệu từ Google Sheets
    2. Đăng nhập vào OnLuyen API
    3. Lấy danh sách giáo viên và học sinh theo file import
    4. Xuất dữ liệu ra Excel
    """)
    
    # Login form
    login_data = create_login_form(key_prefix="case2")
    
    if login_data:
        with st.spinner("Đang xử lý workflow..."):
            try:
                # Progress tracker
                steps = ["Trích xuất Sheets", "Đăng nhập", "Lấy dữ liệu", "Xuất Excel"]
                progress_container = st.empty()
                
                # Step 1: Extract from Google Sheets
                progress_container.empty()
                with progress_container.container():
                    create_progress_tracker(steps, 0)
                
                extractor = GoogleSheetsExtractor()
                sheet_data = extractor.extract_from_drive_link(login_data['drive_link'])
                
                if not sheet_data:
                    show_error_message("Không thể trích xuất dữ liệu từ Google Sheets!")
                    return
                
                show_success_message("Đã trích xuất dữ liệu từ Google Sheets!")
                
                # Step 2: Login
                progress_container.empty()
                with progress_container.container():
                    create_progress_tracker(steps, 1)
                
                client = OnLuyenAPIClient()
                login_result = client.login(
                    username=login_data['admin_email'],
                    password=login_data['password']
                )
                
                if not login_result['success']:
                    show_error_message(f"Đăng nhập thất bại: {login_result.get('error')}")
                    return
                
                show_success_message("Đăng nhập thành công!")
                
                # Step 3: Get data based on import file
                progress_container.empty()
                with progress_container.container():
                    create_progress_tracker(steps, 2)
                
                # Get teachers and students
                teachers_result = client.get_teachers(page_size=1000)
                students_result = client.get_students(page_index=1, page_size=5000)
                
                if not teachers_result['success'] or not students_result['success']:
                    show_error_message("Lỗi lấy dữ liệu từ API!")
                    return
                
                teachers_data = teachers_result.get('data', {}).get('data', [])
                students_data = students_result.get('data', {}).get('data', [])
                
                show_success_message(f"Đã lấy {len(teachers_data)} GV và {len(students_data)} HS")
                
                # Step 4: Export to Excel
                progress_container.empty()
                with progress_container.container():
                    create_progress_tracker(steps, 3)
                
                # Convert to DataFrame
                teachers_df = pd.DataFrame(teachers_data)
                students_df = pd.DataFrame(students_data)
                
                # Create Excel file
                output = io.BytesIO()
                with pd.ExcelWriter(output, engine='openpyxl') as writer:
                    teachers_df.to_excel(writer, sheet_name='Teachers', index=False)
                    students_df.to_excel(writer, sheet_name='Students', index=False)
                    
                    # Add sheet data if available
                    if sheet_data:
                        for sheet_name, sheet_df in sheet_data.items():
                            sheet_df.to_excel(writer, sheet_name=sheet_name[:31], index=False)
                
                output.seek(0)
                
                # Complete
                progress_container.empty()
                with progress_container.container():
                    create_progress_tracker(steps, 4)
                
                show_success_message("Hoàn thành workflow!")
                
                # Download button
                create_download_button(
                    data=output.getvalue(),
                    filename=f"{login_data['school_name']}_Import_Data.xlsx",
                    label="📥 Tải xuống kết quả",
                    key="download_case2"
                )
                
                # Show stats
                st.markdown("### 📊 Thống kê")
                display_stats_cards({
                    "Giáo viên": len(teachers_data),
                    "Học sinh": len(students_data),
                    "Sheets": len(sheet_data) if sheet_data else 0
                })
                
            except Exception as e:
                show_error_message(f"Lỗi workflow: {e}")
                st.exception(e)


def page_teachers():
    """Trang quản lý giáo viên"""
    st.title("👨‍🏫 Danh sách Giáo viên")
    
    # Check authentication
    if not st.session_state.authenticated or not st.session_state.api_client:
        show_warning_message("Vui lòng đăng nhập trước! Sử dụng trang 'OnLuyen API Workflow'")
        return
    
    st.markdown("---")
    
    # Controls
    col1, col2, col3 = st.columns([2, 1, 1])
    
    with col1:
        page_size = st.number_input(
            "Số lượng/trang",
            min_value=10,
            max_value=5000,
            value=1000,
            step=100
        )
    
    with col2:
        if st.button("🔄 Làm mới", use_container_width=True):
            st.session_state.teachers_data = None
    
    with col3:
        fetch_button = st.button("📥 Lấy dữ liệu", type="primary", use_container_width=True)
    
    # Fetch data
    if fetch_button or st.session_state.teachers_data is None:
        with st.spinner("Đang lấy danh sách giáo viên..."):
            try:
                client = st.session_state.api_client
                result = client.get_teachers(page_size=page_size)
                
                if result['success']:
                    data = result.get('data', {})
                    teachers_list = data.get('data', [])
                    total_count = data.get('totalCount', len(teachers_list))
                    
                    st.session_state.teachers_data = teachers_list
                    
                    show_success_message(f"Đã lấy {len(teachers_list)}/{total_count} giáo viên")
                else:
                    show_error_message(f"Lỗi: {result.get('error')}")
                    return
                    
            except Exception as e:
                show_error_message(f"Lỗi: {e}")
                return
    
    # Display data
    if st.session_state.teachers_data:
        teachers_df = pd.DataFrame(st.session_state.teachers_data)
        
        # Stats
        st.markdown("### 📊 Thống kê")
        display_stats_cards({
            "Tổng số GV": len(teachers_df)
        })
        
        st.markdown("---")
        
        # Search
        search_term = st.text_input("🔍 Tìm kiếm", placeholder="Nhập tên, email...")
        
        if search_term:
            # Filter DataFrame
            mask = teachers_df.astype(str).apply(
                lambda x: x.str.contains(search_term, case=False, na=False)
            ).any(axis=1)
            filtered_df = teachers_df[mask]
        else:
            filtered_df = teachers_df
        
        # Display
        st.markdown(f"### 📋 Danh sách ({len(filtered_df)} giáo viên)")
        display_dataframe(filtered_df, height=500)
        
        # Download
        st.markdown("---")
        create_download_button(
            data=filtered_df,
            filename="Teachers_List.xlsx",
            label="📥 Tải xuống danh sách",
            key="download_teachers"
        )


def page_students():
    """Trang quản lý học sinh"""
    st.title("👨‍🎓 Danh sách Học sinh")
    
    # Check authentication
    if not st.session_state.authenticated or not st.session_state.api_client:
        show_warning_message("Vui lòng đăng nhập trước! Sử dụng trang 'OnLuyen API Workflow'")
        return
    
    st.markdown("---")
    
    # Controls
    col1, col2, col3, col4 = st.columns([1, 1, 1, 1])
    
    with col1:
        page_index = st.number_input(
            "Trang",
            min_value=1,
            max_value=100,
            value=1
        )
    
    with col2:
        page_size = st.number_input(
            "Số lượng/trang",
            min_value=10,
            max_value=5000,
            value=5000,
            step=100
        )
    
    with col3:
        if st.button("🔄 Làm mới", use_container_width=True):
            st.session_state.students_data = None
    
    with col4:
        fetch_button = st.button("📥 Lấy dữ liệu", type="primary", use_container_width=True)
    
    # Fetch data
    if fetch_button or st.session_state.students_data is None:
        with st.spinner("Đang lấy danh sách học sinh..."):
            try:
                client = st.session_state.api_client
                result = client.get_students(page_index=page_index, page_size=page_size)
                
                if result['success']:
                    data = result.get('data', {})
                    students_list = data.get('data', [])
                    total_count = data.get('totalCount', len(students_list))
                    
                    st.session_state.students_data = students_list
                    
                    show_success_message(f"Đã lấy {len(students_list)}/{total_count} học sinh")
                else:
                    show_error_message(f"Lỗi: {result.get('error')}")
                    return
                    
            except Exception as e:
                show_error_message(f"Lỗi: {e}")
                return
    
    # Display data
    if st.session_state.students_data:
        students_df = pd.DataFrame(st.session_state.students_data)
        
        # Stats
        st.markdown("### 📊 Thống kê")
        display_stats_cards({
            "Tổng số HS": len(students_df)
        })
        
        st.markdown("---")
        
        # Search
        search_term = st.text_input("🔍 Tìm kiếm", placeholder="Nhập tên, lớp...")
        
        if search_term:
            # Filter DataFrame
            mask = students_df.astype(str).apply(
                lambda x: x.str.contains(search_term, case=False, na=False)
            ).any(axis=1)
            filtered_df = students_df[mask]
        else:
            filtered_df = students_df
        
        # Display
        st.markdown(f"### 📋 Danh sách ({len(filtered_df)} học sinh)")
        display_dataframe(filtered_df, height=500)
        
        # Download
        st.markdown("---")
        create_download_button(
            data=filtered_df,
            filename="Students_List.xlsx",
            label="📥 Tải xuống danh sách",
            key="download_students"
        )


def page_settings():
    """Trang cài đặt"""
    st.title("⚙️ Cài đặt")
    
    st.markdown("---")
    
    # Configuration
    st.subheader("🔧 Cấu hình")
    
    config = st.session_state.config
    
    # Google API settings
    with st.expander("🌐 Google API"):
        st.text_input(
            "Service Account Email",
            value=config.get('GOOGLE_SERVICE_ACCOUNT_EMAIL', ''),
            disabled=True
        )
        st.text_input(
            "Test Sheet ID",
            value=config.get('GOOGLE_TEST_SHEET_ID', ''),
            disabled=True
        )
    
    # OnLuyen API settings
    with st.expander("🏫 OnLuyen API"):
        st.text_input(
            "Auth Base URL",
            value=config.get('ONLUYEN_AUTH_BASE_URL', ''),
            disabled=True
        )
        st.text_input(
            "School API Base URL",
            value=config.get('ONLUYEN_SCHOOL_API_BASE_URL', ''),
            disabled=True
        )
    
    st.markdown("---")
    
    # Session info
    st.subheader("📊 Thông tin phiên làm việc")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.metric("Trạng thái", "Đã đăng nhập" if st.session_state.authenticated else "Chưa đăng nhập")
        if st.session_state.admin_email:
            st.metric("Email", st.session_state.admin_email)
    
    with col2:
        st.metric("Năm học", st.session_state.current_school_year)
        if st.session_state.school_name:
            st.metric("Trường", st.session_state.school_name)
    
    st.markdown("---")
    
    # Actions
    st.subheader("🔨 Hành động")
    
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("🔄 Làm mới cấu hình", use_container_width=True):
            config.reload()
            show_success_message("Đã làm mới cấu hình!")
    
    with col2:
        if st.button("🚪 Đăng xuất", use_container_width=True):
            from .utils import reset_authentication
            reset_authentication()
            show_success_message("Đã đăng xuất!")
            st.rerun()
