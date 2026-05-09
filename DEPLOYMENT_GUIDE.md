# 🚀 Hướng dẫn Deploy School Process lên Web

Hướng dẫn chi tiết từng bước để deploy ứng dụng School Process lên web.

## 📋 Mục lục

1. [Chuẩn bị](#chuẩn-bị)
2. [Deploy lên Streamlit Cloud](#deploy-lên-streamlit-cloud)
3. [Deploy lên Heroku](#deploy-lên-heroku)
4. [Deploy với Docker](#deploy-với-docker)
5. [Troubleshooting](#troubleshooting)

---

## 🎯 Chuẩn bị

### 1. Kiểm tra code

```bash
# Test app local
streamlit run streamlit_app.py

# Kiểm tra dependencies
pip list
```

### 2. Chuẩn bị Git repository

```bash
# Initialize Git (nếu chưa có)
git init

# Add files
git add .

# Commit
git commit -m "Initial commit - Streamlit app"
```

### 3. Tạo GitHub repository

1. Truy cập: https://github.com/new
2. Tạo repository mới (public hoặc private)
3. Copy URL repository

```bash
# Link local repo với GitHub
git remote add origin https://github.com/yourusername/school-process.git

# Push code
git branch -M main
git push -u origin main
```

---

## ☁️ Deploy lên Streamlit Cloud

**Ưu điểm:**
- ✅ Miễn phí
- ✅ Dễ nhất
- ✅ Tự động deploy khi push code
- ✅ HTTPS mặc định
- ✅ Quản lý secrets dễ dàng

**Nhược điểm:**
- ⚠️ Giới hạn resources
- ⚠️ Chỉ cho Python apps

### Bước 1: Đăng ký Streamlit Cloud

1. Truy cập: https://share.streamlit.io
2. Click "Sign up" hoặc "Continue with GitHub"
3. Authorize Streamlit truy cập GitHub

### Bước 2: Deploy app

1. Click "New app"
2. Chọn repository: `yourusername/school-process`
3. Chọn branch: `main`
4. Chọn main file: `streamlit_app.py`
5. Click "Deploy!"

### Bước 3: Cấu hình Secrets

1. Vào app settings (⚙️ icon)
2. Chọn "Secrets"
3. Thêm secrets theo format TOML:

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

4. Click "Save"

### Bước 4: Upload service_account.json

**Cách 1: Embed vào secrets**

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

**Cách 2: Commit file (không khuyến nghị cho production)**

Nếu repository là private, có thể commit file `config/service_account.json`

### Bước 5: Kiểm tra deployment

1. Đợi app build (2-5 phút)
2. Truy cập URL: `https://yourusername-school-process-streamlit-app-xxxxx.streamlit.app`
3. Test các chức năng

### Bước 6: Custom domain (Optional)

1. Vào Settings > General
2. Thêm custom domain
3. Cấu hình DNS theo hướng dẫn

---

## 🟣 Deploy lên Heroku

**Ưu điểm:**
- ✅ Linh hoạt hơn Streamlit Cloud
- ✅ Hỗ trợ nhiều ngôn ngữ
- ✅ Có database add-ons

**Nhược điểm:**
- ⚠️ Có phí (free tier bị giới hạn)
- ⚠️ Phức tạp hơn

### Bước 1: Cài đặt Heroku CLI

**Windows:**
```bash
# Sử dụng Chocolatey
choco install heroku-cli

# Hoặc download installer
# https://devcenter.heroku.com/articles/heroku-cli
```

**Mac:**
```bash
brew tap heroku/brew && brew install heroku
```

**Linux:**
```bash
curl https://cli-assets.heroku.com/install.sh | sh
```

### Bước 2: Login Heroku

```bash
heroku login
```

### Bước 3: Tạo app

```bash
# Tạo app mới
heroku create school-process-app

# Hoặc với tên tự động
heroku create
```

### Bước 4: Set buildpack

```bash
heroku buildpacks:set heroku/python
```

### Bước 5: Set config vars

```bash
# Google API
heroku config:set GOOGLE_SERVICE_ACCOUNT_EMAIL="your-email@project.iam.gserviceaccount.com"
heroku config:set GOOGLE_TEST_SHEET_ID="your-sheet-id"

# OnLuyen API
heroku config:set ONLUYEN_AUTH_BASE_URL="https://oauth.onluyen.vn"
heroku config:set ONLUYEN_SCHOOL_API_BASE_URL="https://school-api.onluyen.vn"

# Paths
heroku config:set DATA_INPUT_DIR="data/input"
heroku config:set DATA_OUTPUT_DIR="data/output"

# Settings
heroku config:set ENVIRONMENT="production"
heroku config:set DEBUG_MODE="false"
```

### Bước 6: Deploy

```bash
# Push code
git push heroku main

# Hoặc từ branch khác
git push heroku your-branch:main
```

### Bước 7: Scale dyno

```bash
# Start web dyno
heroku ps:scale web=1
```

### Bước 8: Mở app

```bash
heroku open
```

### Bước 9: Xem logs

```bash
# Real-time logs
heroku logs --tail

# Recent logs
heroku logs --num 100
```

### Bước 10: Upload service_account.json

**Cách 1: Sử dụng config var**

```bash
# Encode file to base64
cat config/service_account.json | base64 > service_account_base64.txt

# Set config var
heroku config:set GOOGLE_SERVICE_ACCOUNT_BASE64="$(cat service_account_base64.txt)"
```

Trong code, decode:
```python
import base64
import json
import os

encoded = os.getenv('GOOGLE_SERVICE_ACCOUNT_BASE64')
decoded = base64.b64decode(encoded)
credentials = json.loads(decoded)
```

**Cách 2: Commit file**

Nếu repository là private, commit file vào Git.

---

## 🐳 Deploy với Docker

**Ưu điểm:**
- ✅ Chạy ở bất kỳ đâu
- ✅ Consistent environment
- ✅ Dễ scale

**Nhược điểm:**
- ⚠️ Cần hiểu Docker
- ⚠️ Cần infrastructure để host

### Bước 1: Build image

```bash
docker build -t school-process:latest .
```

### Bước 2: Test local

```bash
# Run container
docker run -p 8501:8501 \
  -e GOOGLE_SERVICE_ACCOUNT_EMAIL="your-email" \
  -e GOOGLE_TEST_SHEET_ID="your-sheet-id" \
  -e ONLUYEN_AUTH_BASE_URL="https://oauth.onluyen.vn" \
  -e ONLUYEN_SCHOOL_API_BASE_URL="https://school-api.onluyen.vn" \
  school-process:latest

# Hoặc với .env file
docker run -p 8501:8501 --env-file .env school-process:latest
```

Truy cập: http://localhost:8501

### Bước 3: Push to Docker Hub

```bash
# Login
docker login

# Tag image
docker tag school-process:latest yourusername/school-process:latest

# Push
docker push yourusername/school-process:latest
```

### Bước 4: Deploy lên cloud

**AWS ECS:**
```bash
# Tạo task definition
# Tạo service
# Deploy
```

**Google Cloud Run:**
```bash
# Build và push
gcloud builds submit --tag gcr.io/PROJECT-ID/school-process

# Deploy
gcloud run deploy school-process \
  --image gcr.io/PROJECT-ID/school-process \
  --platform managed \
  --region us-central1 \
  --allow-unauthenticated
```

**Azure Container Instances:**
```bash
# Create resource group
az group create --name school-process-rg --location eastus

# Deploy container
az container create \
  --resource-group school-process-rg \
  --name school-process \
  --image yourusername/school-process:latest \
  --dns-name-label school-process \
  --ports 8501
```

---

## 🐛 Troubleshooting

### Lỗi: ModuleNotFoundError

**Nguyên nhân:** Thiếu dependencies

**Giải pháp:**
```bash
# Cập nhật requirements.txt
pip freeze > requirements.txt

# Redeploy
git add requirements.txt
git commit -m "Update dependencies"
git push
```

### Lỗi: Port already in use

**Nguyên nhân:** Port 8501 đã được sử dụng

**Giải pháp:**
```bash
# Chạy trên port khác
streamlit run streamlit_app.py --server.port 8502
```

### Lỗi: Google API authentication failed

**Nguyên nhân:** Sai credentials hoặc thiếu quyền

**Giải pháp:**
1. Kiểm tra `service_account.json`
2. Kiểm tra quyền truy cập Google Sheets
3. Kiểm tra Sheet ID

### Lỗi: OnLuyen API connection failed

**Nguyên nhân:** Sai credentials hoặc network issue

**Giải pháp:**
1. Kiểm tra email/password
2. Kiểm tra API endpoints
3. Kiểm tra network/firewall

### App chạy chậm

**Giải pháp:**
1. Sử dụng caching:
```python
@st.cache_data(ttl=3600)
def load_data():
    return data
```

2. Optimize DataFrame operations
3. Giảm số lượng reruns
4. Upgrade plan (nếu dùng Streamlit Cloud/Heroku)

### Memory limit exceeded

**Giải pháp:**
1. Giảm page size khi lấy dữ liệu
2. Xử lý data theo batch
3. Clear cache thường xuyên
4. Upgrade plan

---

## 📊 Monitoring

### Streamlit Cloud

- Xem logs trong dashboard
- Xem resource usage
- Set up alerts

### Heroku

```bash
# View metrics
heroku logs --tail

# View dyno status
heroku ps

# View app info
heroku apps:info
```

### Docker

```bash
# View logs
docker logs container-id

# View stats
docker stats container-id
```

---

## 🔄 Updates

### Streamlit Cloud

```bash
# Push changes
git add .
git commit -m "Update feature"
git push

# Streamlit Cloud tự động rebuild
```

### Heroku

```bash
# Push changes
git push heroku main

# Restart app
heroku restart
```

### Docker

```bash
# Rebuild image
docker build -t school-process:latest .

# Push to registry
docker push yourusername/school-process:latest

# Redeploy
```

---

## 🎉 Hoàn thành!

App của bạn đã được deploy thành công! 🚀

**Next steps:**
- ✅ Test tất cả chức năng
- ✅ Set up monitoring
- ✅ Configure custom domain
- ✅ Set up CI/CD
- ✅ Add analytics

**Support:**
- 📧 Email: support@yourapp.com
- 💬 Discord: https://discord.gg/yourserver
- 📖 Docs: https://docs.yourapp.com

---

**Happy Deploying! 🎊**
