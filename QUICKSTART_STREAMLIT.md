# 🚀 Quick Start - Streamlit App

Hướng dẫn nhanh để chạy School Process Streamlit app trong 5 phút!

## ⚡ Chạy ngay (Local)

### Windows

```bash
# 1. Mở terminal tại thư mục project

# 2. Chạy script
run_streamlit.bat
```

### Mac/Linux

```bash
# 1. Mở terminal tại thư mục project

# 2. Cấp quyền thực thi
chmod +x run_streamlit.sh

# 3. Chạy script
./run_streamlit.sh
```

### Hoặc chạy trực tiếp

```bash
streamlit run streamlit_app.py
```

App sẽ tự động mở tại: **http://localhost:8501**

---

## 📦 Cài đặt (Lần đầu)

### 1. Cài đặt Python

Yêu cầu: **Python 3.8+**

Kiểm tra:
```bash
python --version
```

### 2. Tạo Virtual Environment (Khuyến nghị)

```bash
# Tạo venv
python -m venv .venv

# Activate
# Windows:
.venv\Scripts\activate

# Mac/Linux:
source .venv/bin/activate
```

### 3. Cài đặt Dependencies

```bash
pip install -r requirements.txt
```

### 4. Cấu hình Environment

Copy file `.env.example` thành `.env` (nếu có) hoặc tạo file `.env`:

```env
# Google API
GOOGLE_SERVICE_ACCOUNT_EMAIL=your-email@project.iam.gserviceaccount.com
GOOGLE_TEST_SHEET_ID=your-sheet-id
GOOGLE_CREDENTIALS_FILE=config/service_account.json

# OnLuyen API
ONLUYEN_AUTH_BASE_URL=https://oauth.onluyen.vn
ONLUYEN_SCHOOL_API_BASE_URL=https://school-api.onluyen.vn

# Paths
DATA_INPUT_DIR=data/input
DATA_TEMP_DIR=data/temp
DATA_OUTPUT_DIR=data/output
CONFIG_DIR=config

# Settings
ENVIRONMENT=development
DEBUG_MODE=true
```

### 5. Thêm Google Credentials

Đặt file `service_account.json` vào thư mục `config/`

---

## 🎯 Sử dụng App

### 1. Trang chủ (🏠)
- Xem tổng quan
- Hướng dẫn sử dụng

### 2. Xử lý dữ liệu local (📁)
- Upload file Excel giáo viên
- Upload file Excel học sinh
- Click "Xử lý dữ liệu"
- Tải xuống kết quả

### 3. OnLuyen API Workflow (🌐)

**Case 1: Toàn bộ dữ liệu**
1. Điền thông tin đăng nhập
2. Click "Đăng nhập"
3. Đợi xử lý
4. Tải xuống kết quả

**Case 2: Dữ liệu theo file import**
1. Điền thông tin + Google Drive link
2. Click "Đăng nhập"
3. Đợi xử lý
4. Tải xuống kết quả

### 4. Quản lý Giáo viên (👨‍🏫)
- Lấy danh sách giáo viên
- Tìm kiếm
- Xuất Excel

### 5. Quản lý Học sinh (👨‍🎓)
- Lấy danh sách học sinh
- Phân trang
- Tìm kiếm
- Xuất Excel

---

## 🌐 Deploy lên Web

### Streamlit Cloud (Miễn phí)

1. **Push code lên GitHub**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git remote add origin https://github.com/yourusername/school-process.git
   git push -u origin main
   ```

2. **Deploy**
   - Truy cập: https://share.streamlit.io
   - Login với GitHub
   - Click "New app"
   - Chọn repo, branch, file `streamlit_app.py`
   - Click "Deploy"

3. **Thêm Secrets**
   - Vào Settings > Secrets
   - Copy nội dung từ `.env`
   - Save

**Xong!** App của bạn đã online! 🎉

---

## 🐛 Troubleshooting

### Lỗi: streamlit command not found

```bash
pip install streamlit
```

### Lỗi: ModuleNotFoundError

```bash
pip install -r requirements.txt
```

### Lỗi: Port 8501 already in use

```bash
# Chạy trên port khác
streamlit run streamlit_app.py --server.port 8502
```

### App không load được

1. Kiểm tra `.env` file
2. Kiểm tra `service_account.json`
3. Xem logs trong terminal

---

## 📚 Tài liệu đầy đủ

- [README_STREAMLIT.md](README_STREAMLIT.md) - Hướng dẫn chi tiết
- [DEPLOYMENT_GUIDE.md](DEPLOYMENT_GUIDE.md) - Hướng dẫn deploy
- [README.md](README.md) - Tài liệu chính

---

## 🆘 Cần giúp đỡ?

- 📧 Email: support@yourapp.com
- 💬 Issues: https://github.com/yourusername/school-process/issues
- 📖 Docs: https://docs.yourapp.com

---

**Chúc bạn sử dụng app vui vẻ! 🎊**
