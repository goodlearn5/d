/**
 * 嵹基環保清潔工程 — Google Apps Script 自動寄送 Gmail（含現場照片附件）選用範本
 * 預設官網已透過 FormSubmit 直接自動寄送 Gmail 附檔；
 * 若日後想改用 Google 帳號直寄，只需將此程式部署為網頁應用程式（「誰可以存取」選「任何人」），
 * 並將網址填入 assets/js/main.js 的 SITE_CONFIG.customAppsScriptUrl 即可。
 */

var RECIPIENT_EMAIL = "love1981700305@gmail.com";

function doPost(e) {
  try {
    var data = JSON.parse((e && e.postData && e.postData.contents) ? e.postData.contents : "{}");
    var timestamp = data.timestamp || Utilities.formatDate(new Date(), "Asia/Taipei", "yyyy/MM/dd HH:mm");
    var contactName = data.contactName || "未填寫";
    var subject = data.subject || ("【嵹基官網現勘回報】" + (data.location || "") + "（" + contactName + "）");

    var photos = data.photos || [];
    var attachments = [];
    for (var i = 0; i < Math.min(photos.length, 3); i++) {
      var p = photos[i];
      if (!p || !p.base64) continue;
      var bytes = Utilities.base64Decode(p.base64);
      attachments.push(Utilities.newBlob(bytes, p.mimeType || "image/jpeg", p.name || ("現場照片_" + (i + 1) + ".jpg")));
    }

    var bodyLines = [
      "【嵹基環保清潔工程 — 官網回報通知】",
      "━━━━━━━━━━━━━━━━━━",
      "送出時間：" + timestamp,
      "聯絡對象：" + contactName,
      "聯絡電話：" + (data.contactPhone || "未填寫"),
      "客戶信箱：" + (data.contactEmail || "未填寫"),
      "施作地區：" + (data.location || "未填寫"),
      "施作場域：" + (data.siteType || "未填寫"),
      "需求工項：" + (data.serviceTypes || "未填寫"),
      "現場補充：" + (data.siteNotes || "無"),
      "現場照片：" + (attachments.length ? attachments.length + " 張（詳見信件附件）" : "無上傳")
    ];

    var mailOptions = {};
    if (data.contactEmail && String(data.contactEmail).indexOf("@") !== -1) {
      mailOptions.replyTo = data.contactEmail;
    }
    if (attachments.length) {
      mailOptions.attachments = attachments;
    }

    MailApp.sendEmail(RECIPIENT_EMAIL, subject, bodyLines.join("\n"), mailOptions);

    return ContentService
      .createTextOutput(JSON.stringify({ ok: true }))
      .setMimeType(ContentService.MimeType.JSON);
  } catch (err) {
    return ContentService
      .createTextOutput(JSON.stringify({ ok: false, error: String(err) }))
      .setMimeType(ContentService.MimeType.JSON);
  }
}
