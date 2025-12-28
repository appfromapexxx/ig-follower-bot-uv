# Instagram Follow Bot (Modernized)

這是一個自動化追蹤 Instagram 帳號粉絲的工具，已更新為使用現代化的 Selenium 4 語法並整合 `uv` 進行套件管理。

## ⚠️ 免責聲明

此工具僅供教育與研究使用。自動化行為可能違反 Instagram 的社群守則，並導致您的帳號被限制、封禁或刪除。使用此腳本請自行承擔風險。

## 🛠️ 功能特色

- **現代化自動化**：使用 Selenium 4 與 `webdriver-manager`。
- **環境變數管理**：敏感資訊不留痕跡。
- **智慧等待**：動態偵測網頁元素，執行更穩定。
- **擬人化行為**：加入隨機延遲與隨機捲動。
- **uv 支援**：極速的套件安裝與虛擬環境管理。

## 🚀 快速開始

### 1. 安裝 uv
如果您尚未安裝 `uv`，請參考 [官方文件](https://github.com/astral-sh/uv) 進行安裝。

### 2. 初始化環境
在專案根目錄下執行：
```bash
uv sync
```

### 3. 設定環境變數
將專案中的 `.env.example` 複製並命名為 `.env`：
```bash
cp .env.example .env
```
然後編輯 `.env` 檔案，填入您的資訊：
```env
INSTAGRAM_USERNAME=您的帳號
INSTAGRAM_PASSWORD=您的密碼
SIMILAR_ACCOUNT=您想獲取其粉絲的帳號名
```

### 4. 執行腳本
```bash
uv run main.py
```

## 📝 注意事項
- 建議在初次執行時不要開啟 `headless` 模式（預設已關閉），以便觀察登入過程中是否有驗證碼 (CAPTCHA) 需要手動處理。
- 為了帳號安全，建議調整 `main.py` 中的延遲時間或追蹤數量限制。
