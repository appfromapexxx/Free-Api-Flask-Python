# 🇹🇼 台灣姓氏排名 (Taiwan Surname Ranking)

使用台灣政府開放資料平台 (data.gov.tw)，以現代化儀表板呈現台灣姓氏排名統計的 Flask 網頁應用程式。

![專案截圖](1.png)

## ✨ 功能特色

- 📊 **動態圖表**：使用 Chart.js 繪製前 10 大姓氏人口分布趨勢圖
- 📋 **完整列表**：顯示所有姓氏的詳細排名資料
- 🔄 **即時資料**：從 data.gov.tw 取得最新 112 年度統計資料
- 🌙 **現代化深色主題**：玻璃擬態設計風格 (Glassmorphism)
- 📱 **響應式設計**：支援桌面與行動裝置
- 🛡️ **錯誤處理**：完善的 API 錯誤處理機制

## 🛠️ 技術堆疊

| 技術 | 用途 |
| --- | --- |
| Python 3.9+ | 後端程式語言 |
| Flask | 網頁框架 |
| Requests | HTTP 請求 |
| Bootstrap 5 | 前端 UI 框架 |
| Chart.js | 圖表繪製 |
| Feather Icons | 圖示 |

## 📦 安裝與執行

### 使用 uv (推薦)

[uv](https://github.com/astral-sh/uv) 是現代化的 Python 套件管理器，速度快且易於使用。

```bash
# 安裝 uv（如果尚未安裝）
curl -LsSf https://astral.sh/uv/install.sh | sh

# 建立虛擬環境並安裝依賴
uv sync

# 執行應用程式
uv run python main.py
```

### 使用 pip

```bash
# 建立虛擬環境
python -m venv .venv
source .venv/bin/activate  # macOS/Linux
# 或 .venv\Scripts\activate  # Windows

# 安裝依賴
pip install flask requests

# 執行應用程式
python main.py
```

## 🌐 使用方式

1. 啟動應用程式後，開啟瀏覽器訪問：<http://127.0.0.1:5000>
2. 首頁會顯示：
   - 前 10 大姓氏的人口分布圖表
   - 完整的姓氏排名表格

## 📁 專案結構

```text
├── main.py              # Flask 主程式
├── api.py               # API 資料取得模組 (讀取 CSV)
├── pyproject.toml       # 專案配置（依賴管理）
├── .gitignore           # Git 忽略清單
├── templates/
│   ├── index.html       # 首頁模板 (現代化深色主題)
│   └── error.html       # 錯誤頁面模板
└── static/
    ├── bootstrap.min.css
    └── dashboard.css    # 自訂深色主題樣式
```

## 📊 資料來源

- **政府資料開放平臺**：<https://data.gov.tw/>
- **資料集**：[姓氏排名與人數按三階段年齡分](https://data.gov.tw/dataset/126774)
- **資料內容**：台灣姓氏人口統計（15~64 歲年齡層，112 年度）

## 📝 授權

MIT License

## 🙏 致謝

- 感謝內政部戶政司提供的公開資料
- 現代化深色主題設計靈感
