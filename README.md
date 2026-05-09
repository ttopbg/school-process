# 🏫 School Process - Web Application

[![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=Streamlit&logoColor=white)](https://streamlit.io)
[![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![License](https://img.shields.io/badge/License-MIT-green.svg?style=for-the-badge)](LICENSE)

Ứng dụng web xử lý dữ liệu trường học - Phiên bản Streamlit

---

## 🚀 Demo

**Live Demo:** [https://school-process.streamlit.app](https://school-process.streamlit.app) *(Coming soon)*

**Screenshots:**

![Home Page](docs/screenshots/home.png)
![Workflow](docs/screenshots/workflow.png)

---

## ✨ Tính năng

### 📁 Xử lý dữ liệu local
- Upload và xử lý file Excel
- Validation dữ liệu tự động
- Export kết quả chuẩn hóa

### 🌐 OnLuyen API Integration
- **Case 1:** Lấy toàn bộ dữ liệu GV & HS
- **Case 2:** Lấy dữ liệu theo file import từ Google Sheets
- Tự động hóa workflow hoàn chỉnh

### 👥 Quản lý dữ liệu
- Danh sách Giáo viên với search & filter
- Danh sách Học sinh với pagination
- Export Excel với 1 click

---

## 🎯 Quick Start

### 1. Clone repository

```bash
git clone https://github.com/yourusername/school-process.git
cd school-process
```

### 2. Cài đặt dependencies

```bash
pip install -r requirements.txt
```

### 3. Cấu hình

Tạo file `.env`:

```env
GOOGLE_SERVICE_ACCOUNT_EMAIL=your-email@project.iam.gserviceaccount.com
GOOGLE_TEST_SHEET_ID=your-sheet-id
ONLUYEN_AUTH_BASE_URL=https://oauth.onluyen.vn
ONLUYEN_SCHOOL_API_BASE_URL=https://school-api.onluyen.vn
```

### 4. Chạy app

```bash
streamlit run streamlit_app.py
```

Hoặc:

**Windows:** `run_streamlit.bat`
**Mac/Linux:** `./run_streamlit.sh`

App sẽ mở tại: **http://localhost:8501**

---

## 📚 Documentation

| Document | Description |
|----------|-------------|
| [QUICKSTART_STREAMLIT.md](QUICKSTART_STREAMLIT.md) | Hướng dẫn nhanh 5 phút |
| [README_STREAMLIT.md](README_STREAMLIT.md) | Tài liệu chi tiết đầy đủ |
| [DEPLOYMENT_GUIDE.md](DEPLOYMENT_GUIDE.md) | Hướng dẫn deploy lên web |
| [STREAMLIT_FILES_SUMMARY.md](STREAMLIT_FILES_SUMMARY.md) | Tổng hợp files & checklist |
| [STREAMLIT_COMPLETE.md](STREAMLIT_COMPLETE.md) | Tổng kết hoàn thành |

---

## 🌐 Deployment

### Streamlit Cloud (Miễn phí)

1. Push code lên GitHub
2. Truy cập [share.streamlit.io](https://share.streamlit.io)
3. Connect repository
4. Deploy!

**Chi tiết:** [DEPLOYMENT_GUIDE.md](DEPLOYMENT_GUIDE.md)

### Heroku

```bash
heroku create school-process-app
git push heroku main
```

### Docker

```bash
docker build -t school-process .
docker run -p 8501:8501 school-process
```

---

## 🏗️ Cấu trúc

```
SchoolProcess/
├── streamlit_app.py              # Entry point
├── ui_streamlit/                 # UI components
│   ├── utils.py
│   ├── components.py
│   └── pages.py
├── config/                       # Configuration
├── processors/                   # Data processors
├── extractors/                   # Data extractors
├── converters/                   # Data converters
├── .streamlit/                   # Streamlit config
│   ├── config.toml
│   └── secrets.toml
└── docs/                         # Documentation
```

---

## 🛠️ Tech Stack

- **Framework:** Streamlit 1.28+
- **Language:** Python 3.8+
- **Data:** Pandas, OpenPyXL
- **APIs:** Google Sheets API, OnLuyen API
- **Deployment:** Streamlit Cloud, Heroku, Docker

---

## 📊 Features Overview

| Feature | Status | Description |
|---------|--------|-------------|
| 🏠 Home Page | ✅ | Overview & instructions |
| 📁 Local Processing | ✅ | Upload & process Excel files |
| 🌐 API Workflow | ✅ | OnLuyen API integration |
| 👨‍🏫 Teachers Management | ✅ | List, search, export |
| 👨‍🎓 Students Management | ✅ | List, search, export |
| ⚙️ Settings | ✅ | Configuration & logout |
| 📊 Data Visualization | 🔄 | Coming soon |
| 🔐 User Authentication | 🔄 | Coming soon |

---

## 🧪 Testing

```bash
# Run test suite
python test_streamlit.py

# Expected output:
# ✅ ALL TESTS PASSED!
```

---

## 🤝 Contributing

Contributions are welcome!

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 👨‍💻 Author

**Assistant**
- GitHub: [@yourusername](https://github.com/yourusername)
- Email: support@yourapp.com

---

## 🙏 Acknowledgments

- [Streamlit](https://streamlit.io) - Amazing web framework
- [Pandas](https://pandas.pydata.org) - Data processing
- [Google APIs](https://developers.google.com) - Google Sheets integration

---

## 📞 Support

- 📖 [Documentation](docs/)
- 💬 [GitHub Issues](https://github.com/yourusername/school-process/issues)
- 📧 [Email Support](mailto:support@yourapp.com)

---

## 🗺️ Roadmap

- [x] Core features
- [x] Streamlit web app
- [x] Deployment configs
- [ ] Data visualization
- [ ] User authentication
- [ ] Email notifications
- [ ] PDF export
- [ ] Mobile responsive
- [ ] Dark mode
- [ ] Multi-language support

---

## ⭐ Star History

[![Star History Chart](https://api.star-history.com/svg?repos=yourusername/school-process&type=Date)](https://star-history.com/#yourusername/school-process&Date)

---

**Made with ❤️ by Assistant | 2025**

**[⬆ Back to top](#-school-process---web-application)**
