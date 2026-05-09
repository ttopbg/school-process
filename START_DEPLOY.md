# 🚀 BẮT ĐẦU DEPLOY

## ✅ Thư mục này đã sẵn sàng để push lên GitHub!

---

## 📋 Checklist

### ✅ Đã có:

- ✅ `streamlit_app.py` - Entry point
- ✅ `requirements.txt` - Dependencies
- ✅ `.gitignore` - Git ignore (đã config đúng)
- ✅ `README.md` - Documentation
- ✅ `.env.example` - Environment template
- ✅ `LICENSE` - MIT License
- ✅ `ui_streamlit/` - UI components
- ✅ `config/` - Configuration files
- ✅ `processors/` - Data processors
- ✅ `extractors/` - Data extractors
- ✅ `converters/` - Data converters
- ✅ `utils/` - Utilities
- ✅ `.streamlit/` - Streamlit config
- ✅ `data/` - Data directories với .gitkeep
- ✅ `logs/` - Logs directory với .gitkeep

### ✅ Đã xóa:

- ✅ Sensitive files (service_account.json, oauth_credentials.json)
- ✅ __pycache__ directories
- ✅ .env file (chỉ có .env.example)

---

## 🚀 3 Bước Deploy

### Bước 1: Push lên GitHub (5 phút)

```bash
# 1. Mở terminal tại thư mục này
cd d:\VScode\tools\SchoolProcess-Streamlit

# 2. Initialize Git
git init

# 3. Add all files
git add .

# 4. Commit
git commit -m "Initial commit - School Process Streamlit App"

# 5. Tạo repo trên GitHub: https://github.com/new
#    - Tên: school-process-streamlit
#    - Public
#    - Không add README (đã có)

# 6. Link và push (thay YOUR_USERNAME)
git remote add origin https://github.com/YOUR_USERNAME/school-process-streamlit.git
git branch -M main
git push -u origin main
```

### Bước 2: Deploy lên Streamlit Cloud (3 phút)

```
1. Truy cập: https://share.streamlit.io
2. Login với GitHub
3. Click "New app"
4. Chọn:
   - Repository: YOUR_USERNAME/school-process-streamlit
   - Branch: main
   - Main file: streamlit_app.py
5. Click "Deploy!"
```

### Bước 3: Thêm Secrets (2 phút)

```
1. Vào app > Settings > Secrets
2. Copy nội dung từ .env.example
3. Điền vào secrets
4. Save
```

**Done! 🎉**

---

## 📖 Hướng dẫn chi tiết

Xem file: **[DEPLOY_TO_STREAMLIT.md](DEPLOY_TO_STREAMLIT.md)**

---

## ⚠️ LƯU Ý QUAN TRỌNG

### 🔐 Secrets

**KHÔNG BAO GIỜ commit các file sau:**
- ❌ `.env`
- ❌ `config/service_account.json`
- ❌ `config/oauth_credentials.json`
- ❌ `config/oauth_token.pickle`
- ❌ `.streamlit/secrets.toml` (nếu có data thật)

**File `.gitignore` đã được config để ignore các file này!**

### 📝 Chuẩn bị Secrets

Trước khi deploy, chuẩn bị:

1. **Google Service Account JSON**
   - Lấy từ Google Cloud Console
   - Sẽ paste vào Streamlit Secrets

2. **Environment Variables**
   - Copy từ `.env.example`
   - Điền giá trị thật vào Streamlit Secrets

---

## 🎯 Sau khi Deploy

### Test App

1. ✅ Trang chủ hiển thị
2. ✅ Upload file Excel
3. ✅ Login OnLuyen API
4. ✅ Lấy danh sách GV/HS
5. ✅ Export Excel

### Share URL

```
https://YOUR_USERNAME-school-process-streamlit-xxxxx.streamlit.app
```

### Monitor

- Xem logs: Menu (⋮) > Manage app > Logs
- Xem analytics: Menu (⋮) > Analytics

---

## 🔄 Cập nhật App

```bash
# 1. Sửa code
# 2. Commit và push
git add .
git commit -m "Update: description"
git push

# 3. Streamlit Cloud tự động rebuild!
```

---

## 🐛 Troubleshooting

### Lỗi thường gặp:

**1. ModuleNotFoundError**
- Thêm module vào `requirements.txt`
- Push lại

**2. Google API Error**
- Kiểm tra secrets
- Kiểm tra service account JSON format

**3. OnLuyen API Error**
- Kiểm tra credentials trong secrets
- Kiểm tra API endpoints

**Xem logs:**
```
Menu (⋮) > Manage app > Logs
```

---

## 📞 Support

**Documentation:**
- [DEPLOY_TO_STREAMLIT.md](DEPLOY_TO_STREAMLIT.md) - Chi tiết đầy đủ
- [README.md](README.md) - Tổng quan app
- [QUICKSTART_STREAMLIT.md](QUICKSTART_STREAMLIT.md) - Quick start

**Resources:**
- [Streamlit Docs](https://docs.streamlit.io)
- [Streamlit Cloud Docs](https://docs.streamlit.io/streamlit-community-cloud)
- [GitHub Docs](https://docs.github.com)

---

## 🎉 Sẵn sàng!

Thư mục này đã **100% sẵn sàng** để push lên GitHub và deploy!

**Bắt đầu ngay:**

```bash
cd d:\VScode\tools\SchoolProcess-Streamlit
git init
git add .
git commit -m "Initial commit"
```

**Happy Deploying! 🚀**
