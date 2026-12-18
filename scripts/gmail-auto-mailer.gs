/**
 * 嵹基環保清潔工程 — Google Apps Script 自動寄信範本（選用）
 * 若不透過 FormSubmit，或希望在任何環境（包含雙擊本機 file://）都能 100% 背景直寄 Gmail：
 * 1. 前往 https://script.google.com/ 以收件帳號建立新專案並貼上此段程式碼。
 * 2. 點選「部署」→「新增部署作業」→ 類型選「網頁應用程式」→ 誰可以存取選「任何人」。
 * 3. 複製產生的 Web App URL（https://script.google.com/macros/s/.../exec），
 *    填入 assets/js/main.js 的 SITE_CONFIG.customAppsScriptUrl 即可。
 */

function doPost(e) {
  var RECIPIENT = "love1981700305@gmail.com";
  try {
    var data = JSON.parse(e.postData.contents || "{}");
    var subject = data.subject || "【嵹基官網現勘預約】新表單通知";
    var bodyLines = [
      "嵹基環保清潔工程 — 官網自動預約通知",
      "----------------------------------------",
      "送出時間：" + (data.timestamp || ""),
      "聯絡人／單位：" + (data.contactName || ""),
      "聯絡電話：" + (data.contactPhone || ""),
      "客戶信箱：" + (data.contactEmail || "未填寫"),
      "施作地區：" + (data.location || ""),
      "施作場域：" + (data.siteType || ""),
      "需求工項：" + (data.serviceTypes || ""),
      "現場狀況補充：" + (data.siteNotes || "無")
    ];

    var mailOptions = {};
    if (data.contactEmail && data.contactEmail.indexOf("@") !== -1) {
      mailOptions.replyTo = data.contactEmail;
    }

    MailApp.sendEmail(RECIPIENT, subject, bodyLines.join("\n"), mailOptions);

    return ContentService
      .createTextOutput(JSON.stringify({ ok: true }))
      .setMimeType(ContentService.MimeType.JSON);
  } catch (err) {
    return ContentService
      .createTextOutput(JSON.stringify({ ok: false, error: String(err) }))
      .setMimeType(ContentService.MimeType.JSON);
  }
}
