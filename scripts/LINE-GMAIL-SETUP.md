# 嵹基官網「現場照片 ＋ Gmail ＋ LINE 官方帳號」雙重自動通報設定指南

因官網託管於公開 GitHub Pages，為避免 **LINE Channel Access Token** 外洩，所有 LINE 推播與 Gmail 寄信皆透過您自己的免費 **Google Apps Script**（綁定 `love1981700305@gmail.com`）在背景安全執行。只需設定一次（約 5 分鐘），之後所有客戶填單＋拍照上傳，都會**同時自動送達 Gmail（夾帶照片原檔附件）與 LINE 官方帳號（文字明細＋現場照片）**。

---

## 步驟一：取得 LINE 官方帳號的 Messaging API 金鑰

1. 登入 **LINE Official Account Manager**（`https://manager.line.biz/`），點選「嵹基環保清潔工程」官方帳號。
2. 右上角 **「設定」** → 左側 **「Messaging API」** → 點選 **「啟用 Messaging API」**（若尚未綁定 Provider，輸入如 `嵹基環保` 即可建立）。
3. 接著前往 **LINE Developers Console**（`https://developers.line.biz/console/`），點進同一個 Channel → 切到 **「Messaging API」** 分頁：
   - 拉到最下方 **Channel access token (long-lived)**，點 **`Issue`** 產生一串長金鑰並先複製備用（**切勿貼進公開 GitHub 或前端網頁！**）。

---

## 步驟二：部署 Google Apps Script

1. 使用 `love1981700305@gmail.com` 登入 [Google Apps Script](https://script.google.com/) → 點 **「新專案」**。
2. 刪除編輯器裡預設的 `function myFunction(){}`，把本專案內 [`scripts/gmail-auto-mailer.gs`](gmail-auto-mailer.gs) 的內容**完整貼上**並按儲存（⌘S）。
3. 點左側齒輪 **「專案設定」** → 拉到最下面 **「指令碼屬性」** → 點 **「新增指令碼屬性」**：
   - 屬性：`LINE_CHANNEL_ACCESS_TOKEN`
   - 值：貼上剛才在 LINE Developers 產生的長金鑰。
   - 按 **「儲存指令碼屬性」**。
4. 點右上角 **「部署」** → **「新增部署作業」**：
   - 選取類型：⚙️ **「網頁應用程式」**
   - 執行身分：**「我（love1981700305@gmail.com）」**
   - 誰可以存取：**「任何人」**
   - 按 **「部署」** → 完成 Google 權限授權（點 `進階` → `前往專案（不安全）` → `允許`）。
5. 複製產生出來的 **網頁應用程式網址**（長得像 `https://script.google.com/macros/s/AKfycb.../exec`）。

---

## 步驟三：暗號 1 秒自動綁定 LINE 接收對象（免查 User ID）

1. 回到 **LINE Developers Console** → **Messaging API** 分頁 → 找到 **Webhook settings**：
   - 將剛才複製的 `https://script.google.com/macros/s/.../exec` 貼進 **Webhook URL**，按 **Update**，並開啟 **Use webhook**。
2. 打開手機 LINE：
   - **想讓個人帳號收通知**：直接用手機傳給你們的 LINE 官方帳號這句暗號：`綁定嵹基回報888`
   - **想讓派工群組收通知**：先把官方帳號邀請進內部派工群組，再在群組內發送：`綁定嵹基回報888`
3. 看到官方帳號自動回覆「**✅ 已成功綁定嵹基官網回報通知**」，就代表綁定完成！

---

## 步驟四：把部署網址填入網站 `main.js`

將 `https://script.google.com/macros/s/.../exec` 貼進專案 [`assets/js/main.js`](../assets/js/main.js) 第 19 行：

```js
customAppsScriptUrl: "https://script.google.com/macros/s/你的ID/exec",
```

再執行 `git commit && git push`（或直接把網址丟給我，我幫你填入並重新推送上線），就完成 **Gmail 附檔 ＋ LINE 官方帳號圖文雙推**！

---

### 補充：常見錯誤排解（401 / 302）
- **`401 Unauthorized`（或打開網址被導向 Google 登入頁）**：
  代表部署時「誰可以存取」選成了「僅限我自己」或「任何擁有 Google 帳戶的使用者」。請在 Apps Script 點「**部署 → 管理部署作業 → ✏️ 編輯**」把「誰可以存取」改成最底下的 **`任何人`** 並按「部署」（同網址會立即生效）。若畫面沒有「任何人」選項，代表用的是學校／公司 Google Workspace 帳號，請改用一般個人 `@gmail.com` 帳號部署。
- **LINE 後台點 `Verify` 顯示 `302`**：
  Google Apps Script 回應 `POST` 時固定會先發一次 `302` 內部轉址，LINE 的 `Verify` 鈕有時會報 `302`，但實際傳訊息時 LINE 會跟著轉址；請**直接開啟 `Use webhook`** 並用手機對官方帳號傳 `綁定嵹基回報888`，只要有自動回覆「✅ 已成功綁定」就代表正常！

### 補充：LINE 免費推播額度提醒
- LINE 官方帳號「輕用量（免費版）」每月提供 **200 則免費推播**（每次表單提交不管夾 1～3 張照片，都會打包進**同一個 Push 請求**內計算，省額度又不會洗版）。
- 所有現場照片亦會自動備份於 `love1981700305@gmail.com` 的 Google 雲端硬碟 **`嵹基官網現勘回報照片`** 資料夾，並附在 Gmail 信件附件中，不怕 LINE 圖片過期。
