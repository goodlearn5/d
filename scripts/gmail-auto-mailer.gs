/**
 * 嵹基環保清潔工程 — Google Apps Script「Gmail 附檔 ＋ LINE 官方帳號圖文推播」雙重自動回報引擎
 *
 * 功能：
 * 1) 接收官網預約／回報表單（含最多 3 張現場壓縮 JPEG 照片）。
 * 2) 將照片存進 Google 雲端硬碟專屬資料夾「嵹基官網現勘回報照片」。
 * 3) 自動寄送 Email（夾帶完整現場照片附件）至 love1981700305@gmail.com。
 * 4) 透過 LINE Messaging API 自動推播「文字明細 ＋ 現場照片」至綁定之管理員或內部群組。
 * 5) 內建 LINE Webhook 暗號綁定：在官方帳號對話框或已拉入官方帳號的群組輸入「綁定嵹基回報888」，
 *    即可自動紀錄接收對象 ID，免人工查找 33 碼 User ID / Group ID。
 *
 * 完整設定步驟請參考同目錄下之 LINE-GMAIL-SETUP.md
 */

var DEFAULT_RECIPIENT_EMAIL = "love1981700305@gmail.com";
var DRIVE_FOLDER_NAME = "嵹基官網現勘回報照片";
var BIND_SECRET_PHRASE = "綁定嵹基回報888";

function getConfig_() {
  var props = PropertiesService.getScriptProperties();
  return {
    emailTo: props.getProperty("RECIPIENT_EMAIL") || DEFAULT_RECIPIENT_EMAIL,
    lineToken: props.getProperty("LINE_CHANNEL_ACCESS_TOKEN") || "",
    lineTargets: JSON.parse(props.getProperty("LINE_TARGET_IDS") || "[]")
  };
}

function getOrCreateDriveFolder_() {
  var it = DriveApp.getFoldersByName(DRIVE_FOLDER_NAME);
  if (it.hasNext()) {
    return it.next();
  }
  return DriveApp.createFolder(DRIVE_FOLDER_NAME);
}

function savePhotosToDriveAndBlobs_(photos, timestampLabel, contactName) {
  var blobs = [];
  var fileLinks = [];
  var lineImageUrls = [];

  if (!photos || !photos.length) {
    return { blobs: blobs, fileLinks: fileLinks, lineImageUrls: lineImageUrls };
  }

  var folder = getOrCreateDriveFolder_();
  var safePrefix = (timestampLabel + "_" + contactName).replace(/[^\w\u4e00-\u9fa5\-]/g, "_");

  for (var i = 0; i < Math.min(photos.length, 3); i++) {
    var p = photos[i];
    if (!p || !p.base64) continue;
    var mime = p.mimeType || "image/jpeg";
    var fname = safePrefix + "_" + (p.name || ("現場照片_" + (i + 1) + ".jpg"));
    var bytes = Utilities.base64Decode(p.base64);
    var blob = Utilities.newBlob(bytes, mime, fname);
    blobs.push(blob);

    try {
      var driveFile = folder.createFile(blob);
      driveFile.setSharing(DriveApp.Access.ANYONE_WITH_LINK, DriveApp.Permission.VIEW);
      var fid = driveFile.getId();
      fileLinks.push("照片" + (i + 1) + "：" + driveFile.getUrl());
      // LINE Messaging API image URL（若遭 Google CDN 擋住，程式會自動降級送純文字含連結）
      lineImageUrls.push("https://lh3.googleusercontent.com/d/" + fid + "=w1280");
    } catch (driveErr) {
      Logger.log("Drive save error: " + driveErr);
    }
  }

  return { blobs: blobs, fileLinks: fileLinks, lineImageUrls: lineImageUrls };
}

function sendLinePush_(token, targetId, messages) {
  var res = UrlFetchApp.fetch("https://api.line.me/v2/bot/message/push", {
    method: "post",
    contentType: "application/json",
    headers: { Authorization: "Bearer " + token },
    payload: JSON.stringify({ to: targetId, messages: messages }),
    muteHttpExceptions: true
  });
  return res.getResponseCode();
}

function sendLineReply_(token, replyToken, text) {
  UrlFetchApp.fetch("https://api.line.me/v2/bot/message/reply", {
    method: "post",
    contentType: "application/json",
    headers: { Authorization: "Bearer " + token },
    payload: JSON.stringify({
      replyToken: replyToken,
      messages: [{ type: "text", text: text }]
    }),
    muteHttpExceptions: true
  });
}

function handleLineWebhook_(payload) {
  var cfg = getConfig_();
  var events = payload.events || [];
  var props = PropertiesService.getScriptProperties();
  var targets = cfg.lineTargets.slice();

  for (var i = 0; i < events.length; i++) {
    var ev = events[i];
    if (ev.type !== "message" || !ev.message || ev.message.type !== "text") continue;
    var text = (ev.message.text || "").trim();
    if (text !== BIND_SECRET_PHRASE) continue;

    var src = ev.source || {};
    var targetId = src.groupId || src.roomId || src.userId || "";
    if (!targetId) continue;

    if (targets.indexOf(targetId) === -1) {
      targets.push(targetId);
      props.setProperty("LINE_TARGET_IDS", JSON.stringify(targets));
    }

    if (cfg.lineToken && ev.replyToken) {
      var label = src.groupId ? "群組" : (src.roomId ? "聊天室" : "個人帳號");
      sendLineReply_(
        cfg.lineToken,
        ev.replyToken,
        "✅ 已成功綁定嵹基官網回報通知（" + label + "）。之後有客戶送出表單與現場照片，會同步自動推播到這裡！"
      );
    }
  }
}

function doPost(e) {
  try {
    var raw = (e && e.postData && e.postData.contents) ? e.postData.contents : "{}";
    var data = JSON.parse(raw);

    // 1. 判斷是否為 LINE Webhook 事件
    if (data.events && Array.isArray(data.events)) {
      handleLineWebhook_(data);
      return ContentService
        .createTextOutput(JSON.stringify({ ok: true, webhook: true }))
        .setMimeType(ContentService.MimeType.JSON);
    }

    // 2. 處理官網現勘回報表單
    var cfg = getConfig_();
    var timestamp = data.timestamp || Utilities.formatDate(new Date(), "Asia/Taipei", "yyyy/MM/dd HH:mm");
    var contactName = data.contactName || "未填寫";
    var subject = data.subject || ("【嵹基官網現勘回報】" + (data.location || "") + "（" + contactName + "）");

    var media = savePhotosToDriveAndBlobs_(data.photos || [], timestamp, contactName);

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
      "現場照片：" + (media.blobs.length ? media.blobs.length + " 張" : "無上傳")
    ];

    if (media.fileLinks.length) {
      bodyLines.push("━━━━━━━━━━━━━━━━━━");
      bodyLines.push("雲端備份照片連結：");
      bodyLines = bodyLines.concat(media.fileLinks);
    }

    var fullText = bodyLines.join("\n");

    // 2a. 寄送 Gmail（夾帶現場照片附件）
    var mailOptions = {};
    if (data.contactEmail && String(data.contactEmail).indexOf("@") !== -1) {
      mailOptions.replyTo = data.contactEmail;
    }
    if (media.blobs.length) {
      mailOptions.attachments = media.blobs;
    }
    MailApp.sendEmail(cfg.emailTo, subject, fullText, mailOptions);

    // 2b. 推播 LINE 官方帳號（文字 ＋ 最多 3 張現場照片）
    var lineSent = false;
    if (cfg.lineToken && cfg.lineTargets.length) {
      var messages = [{ type: "text", text: fullText }];
      for (var k = 0; k < Math.min(media.lineImageUrls.length, 3); k++) {
        messages.push({
          type: "image",
          originalContentUrl: media.lineImageUrls[k],
          previewImageUrl: media.lineImageUrls[k]
        });
      }

      for (var t = 0; t < cfg.lineTargets.length; t++) {
        var code = sendLinePush_(cfg.lineToken, cfg.lineTargets[t], messages);
        if (code >= 200 && code < 300) {
          lineSent = true;
        } else {
          // 若圖片訊息因 LINE 抓取限制失敗，立刻降級重送純文字（內含雲端照片連結）
          var fallbackCode = sendLinePush_(cfg.lineToken, cfg.lineTargets[t], [{ type: "text", text: fullText }]);
          if (fallbackCode >= 200 && fallbackCode < 300) {
            lineSent = true;
          }
        }
      }
    }

    return ContentService
      .createTextOutput(JSON.stringify({ ok: true, emailSent: true, lineSent: lineSent }))
      .setMimeType(ContentService.MimeType.JSON);
  } catch (err) {
    return ContentService
      .createTextOutput(JSON.stringify({ ok: false, error: String(err) }))
      .setMimeType(ContentService.MimeType.JSON);
  }
}

function doGet() {
  return ContentService
    .createTextOutput("嵹基環保清潔工程 Gmail + LINE 自動回報端點運作中")
    .setMimeType(ContentService.MimeType.TEXT);
}
