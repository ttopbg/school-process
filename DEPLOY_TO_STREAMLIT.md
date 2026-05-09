# 🚀 Deploy lên Streamlit Cloud qua GitHub

Hướng dẫn từng bước để deploy app lên Streamlit Cloud.

---

## 📋 Chuẩn bị

### 1. Kiểm tra files

Đảm bảo bạn có các files sau:

```
SchoolProcess-Streamlit/
├── streamlit_app.py          ✅ Entry point
├── requirements.txt          ✅ Dependencies
├── .gitignore               ✅ Git ignore
├── README.md                ✅ Documentation
├── .env.example             ✅ Environment template
├── ui_streamlit/            ✅ UI components
├── config/                  ✅ Configuration
├── processors/              ✅ Data processors
├── extractors/              ✅ Data extractors
├── converters/              ✅ Data converters
├── utils/                   ✅ Utilities
├── .streamlit/              ✅ Streamlit config
│   ├── config.toml
│   └── secrets.toml
└── data/                    ✅ Data directories
    ├── input/
    ├── output/
    └── temp/
```

### 2. Cấu hình secrets

**QUAN TRỌNG:** Không commit file `.env` hoặc `secrets.toml` lên GitHub!

Chuẩn bị nội dung secrets từ file `.env.example`:

```toml
# Google API
GOOGLE_SERVICE_ACCOUNT_EMAIL = "your-email@project.iam.gserviceaccount.com"
GOOGLE_TEST_SHEET_ID = "your-sheet-id"
GOOGLE_CREDENTIALS_FILE = "config/service_account.json"

# OnLuyen API
ONLUYEN_AUTH_BASE_URL = "https://oauth.onluyen.vn"
ONLUYEN_SCHOOL_API_BASE_URL = "https://school-api.onluyen.vn"
ONLUYEN_API_TIMEOUT = "30"

# Paths
DATA_INPUT_DIR = "data/input"
DATA_TEMP_DIR = "data/temp"
DATA_OUTPUT_DIR = "data/output"
CONFIG_DIR = "config"

# Settings
ENVIRONMENT = "production"
DEBUG_MODE = "false"
```

---

## 🔧 Bước 1: Push lên GitHub

### 1.1. Initialize Git

```bash
cd d:\VScode\tools\SchoolProcess-Streamlit

git init
```

### 1.2. Add files

```bash
git add .
```

### 1.3. Commit

```bash
git commit -m "Initial commit - Streamlit web app"
```

### 1.4. Tạo repository trên GitHub

1. Truy cập: https://github.com/new
2. Tên repository: `school-process-streamlit`
3. Description: `School Process - Streamlit Web Application`
4. Chọn **Public** (để deploy miễn phí trên Streamlit Cloud)
5. **KHÔNG** chọn "Add README" (đã có sẵn)
6. Click "Create repository"

### 1.5. Link và push

```bash
# Thay YOUR_USERNAME bằng username GitHub của bạn
git remote add origin https://github.com/YOUR_USERNAME/school-process-streamlit.git

git branch -M main

git push -u origin main
```

**✅ Xong bước 1!** Code đã lên GitHub.

---

## ☁️ Bước 2: Deploy lên Streamlit Cloud

### 2.1. Đăng ký Streamlit Cloud

1. Truy cập: https://share.streamlit.io
2. Click "Sign up" hoặc "Continue with GitHub"
3. Authorize Streamlit truy cập GitHub của bạn

### 2.2. Deploy app

1. Click "New app" (hoặc "Create app")

2. Điền thông tin:
   - **Repository:** `YOUR_USERNAME/school-process-streamlit`
   - **Branch:** `main`
   - **Main file path:** `streamlit_app.py`
   - **App URL:** `school-process` (hoặc tên bạn muốn)

3. Click "Deploy!"

### 2.3. Đợi deployment

- Streamlit Cloud sẽ:
  - Clone repository
  - Install dependencies từ `requirements.txt`
  - Build và start app
  - Thời gian: 2-5 phút

### 2.4. Xem logs

- Nếu có lỗi, xem logs ở phần "Manage app" > "Logs"
- Kiểm tra:
  - Dependencies có đầy đủ không
  - Syntax errors
  - Import errors

---

## 🔐 Bước 3: Thêm Secrets

### 3.1. Mở Settings

1. Vào app đã deploy
2. Click menu (⋮) ở góc phải
3. Chọn "Settings"
4. Chọn tab "Secrets"

### 3.2. Thêm secrets

Copy nội dung từ file `.env.example` và điền vào:

```toml
# Google API
GOOGLE_SERVICE_ACCOUNT_EMAIL = "your-email@project.iam.gserviceaccount.com"
GOOGLE_TEST_SHEET_ID = "your-sheet-id"
GOOGLE_CREDENTIALS_FILE = "config/service_account.json"

# OnLuyen API
ONLUYEN_AUTH_BASE_URL = "https://oauth.onluyen.vn"
ONLUYEN_SCHOOL_API_BASE_URL = "https://school-api.onluyen.vn"
ONLUYEN_API_TIMEOUT = "30"

# Paths
DATA_INPUT_DIR = "data/input"
DATA_TEMP_DIR = "data/temp"
DATA_OUTPUT_DIR = "data/output"
CONFIG_DIR = "config"

# Settings
ENVIRONMENT = "production"
DEBUG_MODE = "false"
```

### 3.3. Thêm Google Service Account (nếu cần)

**Option 1: Embed JSON vào secrets**

```toml
[google]
service_account_json = '''
{
  "type": "service_account",
  "project_id": "your-project",
  "private_key_id": "...",
  "private_key": "-----BEGIN PRIVATE KEY-----\n...\n-----END PRIVATE KEY-----\n",
  "client_email": "...",
  "client_id": "...",
  "auth_uri": "https://accounts.google.com/o/oauth2/auth",
  "token_uri": "https://oauth2.googleapis.com/token",
  "auth_provider_x509_cert_url": "https://www.googleapis.com/oauth2/v1/certs",
  "client_x509_cert_url": "..."
}
'''
```

**Option 2: Commit file (nếu repo là private)**

Nếu repository là **private**, có thể commit file `config/service_account.json` trực tiếp.

### 3.4. Save secrets

Click "Save" ở dưới cùng.

App sẽ tự động restart với secrets mới.

---

## ✅ Bước 4: Kiểm tra App

### 4.1. Truy cập app

URL sẽ có dạng:
```
https://YOUR_USERNAME-school-process-streamlit-xxxxx.streamlit.app
```

### 4.2. Test các chức năng

1. ✅ Trang chủ hiển thị đúng
2. ✅ Upload file Excel
3. ✅ Login OnLuyen API
4. ✅ Lấy danh sách GV/HS
5. ✅ Export Excel

### 4.3. Nếu có lỗi

**Xem logs:**
- Menu (⋮) > "Manage app" > "Logs"

**Lỗi thường gặp:**

1. **ModuleNotFoundError**
   - Kiểm tra `requirements.txt`
   - Thêm missing module

2. **Google API Error**
   - Kiểm tra secrets
   - Kiểm tra service account JSON

3. **OnLuyen API Error**
   - Kiểm tra credentials
   - Kiểm tra API endpoints

---

## 🔄 Bước 5: Cập nhật App

### 5.1. Sửa code local

```bash
# Sửa code trong thư mục SchoolProcess-Streamlit
```

### 5.2. Commit và push

```bash
git add .
git commit -m "Update: description of changes"
git push
```

### 5.3. Auto-deploy

Streamlit Cloud sẽ **tự động** rebuild và deploy app mới!

---

## 🎯 Bước 6: Share App

### 6.1. Copy URL

```
https://YOUR_USERNAME-school-process-streamlit-xxxxx.streamlit.app
```

### 6.2. Share với users

- Email
- Slack
- Teams
- Internal wiki

### 6.3. Custom domain (Optional)

1. Settings > General
2. Add custom domain
3. Configure DNS

---

## 📊 Monitoring

### Xem usage

- Menu (⋮) > "Analytics"
- Xem số lượng users
- Xem usage patterns

### Xem logs

- Menu (⋮) > "Manage app" > "Logs"
- Real-time logs
- Error tracking

---

## 🐛 Troubleshooting

### App không start

**Kiểm tra:**
1. `requirements.txt` có đầy đủ không
2. `streamlit_app.py` có syntax error không
3. Secrets có đúng format không

**Xem logs:**
```
Menu (⋮) > Manage app > Logs
```

### Import errors

**Thêm vào `requirements.txt`:**
```txt
missing-package>=version
```

**Push lại:**
```bash
git add requirements.txt
git commit -m "Add missing dependency"
git push
```

### Secrets không work

**Kiểm tra:**
1. Format TOML đúng chưa
2. Có typo không
3. Có missing quotes không

**Restart app:**
```
Menu (⋮) > Reboot app
```

---

## 🎉 Hoàn thành!

App của bạn đã online tại:
```
https://YOUR_USERNAME-school-process-streamlit-xxxxx.streamlit.app
```

**Next steps:**
- ✅ Share URL với users
- ✅ Monitor usage
- ✅ Collect feedback
- ✅ Add features

---

## 📞 Support

**Documentation:**
- [Streamlit Cloud Docs](https://docs.streamlit.io/streamlit-community-cloud)
- [GitHub Docs](https://docs.github.com)

**Community:**
- [Streamlit Forum](https://discuss.streamlit.io)
- [GitHub Issues](https://github.com/YOUR_USERNAME/school-process-streamlit/issues)

---

**Happy Deploying! 🚀**
