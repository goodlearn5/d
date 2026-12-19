/**
 * 嵹基環保清潔工程 — 單一主師傅免登入現場派工單與完工拍照回傳腳本
 */
(function () {
  "use strict";

  var CFG = window.JIANGJI_CONFIG;
  if (!CFG) return;

  var params = new URLSearchParams(window.location.search);
  var token = (params.get("t") || params.get("token") || "").trim();

  var loadingEl = document.getElementById("dispatch-loading");
  var errorEl = document.getElementById("dispatch-error");
  var contentEl = document.getElementById("dispatch-content");

  var lightboxEl = document.getElementById("img-lightbox");
  var lightboxImg = document.getElementById("img-lightbox-target");
  var lightboxClose = document.getElementById("img-lightbox-close");

  var afterDataUrl = "";
  var beforeDataUrl = "";

  function escapeHtml(s) {
    return String(s || "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;")
      .replace(/'/g, "&#39;");
  }

  function formatTime(iso) {
    if (!iso) return "";
    var d = new Date(iso);
    if (isNaN(d.getTime())) return iso;
    return (
      d.getFullYear() +
      "/" +
      String(d.getMonth() + 1).padStart(2, "0") +
      "/" +
      String(d.getDate()).padStart(2, "0") +
      " " +
      String(d.getHours()).padStart(2, "0") +
      ":" +
      String(d.getMinutes()).padStart(2, "0")
    );
  }

  function showError(msg) {
    if (loadingEl) loadingEl.hidden = true;
    if (contentEl) contentEl.hidden = true;
    if (errorEl) {
      errorEl.textContent = msg;
      errorEl.hidden = false;
    }
  }

  if (lightboxClose && lightboxEl) {
    lightboxClose.addEventListener("click", function () {
      lightboxEl.hidden = true;
      lightboxImg.src = "";
    });
    lightboxEl.addEventListener("click", function (e) {
      if (e.target === lightboxEl) {
        lightboxEl.hidden = true;
        lightboxImg.src = "";
      }
    });
  }

  function compressToDataUrl(file) {
    return new Promise(function (resolve, reject) {
      var reader = new FileReader();
      reader.onerror = function () {
        reject(new Error("讀取照片失敗"));
      };
      reader.onload = function (ev) {
        var img = new Image();
        img.onerror = function () {
          reject(new Error("不支援的照片格式"));
        };
        img.onload = function () {
          var w = img.naturalWidth || img.width;
          var h = img.naturalHeight || img.height;
          var maxEdge = 1280;
          if (w > maxEdge || h > maxEdge) {
            if (w >= h) {
              h = Math.round((h * maxEdge) / w);
              w = maxEdge;
            } else {
              w = Math.round((w * maxEdge) / h);
              h = maxEdge;
            }
          }
          var canvas = document.createElement("canvas");
          canvas.width = w;
          canvas.height = h;
          var ctx = canvas.getContext("2d");
          ctx.fillStyle = "#ffffff";
          ctx.fillRect(0, 0, w, h);
          ctx.drawImage(img, 0, 0, w, h);
          resolve(canvas.toDataURL("image/jpeg", 0.82));
        };
        img.src = ev.target.result;
      };
      reader.readAsDataURL(file);
    });
  }

  var afterFileEl = document.getElementById("wk-after-file");
  var beforeFileEl = document.getElementById("wk-before-file");
  var afterPreview = document.getElementById("wk-after-preview");
  var beforePreview = document.getElementById("wk-before-preview");
  var afterPh = document.getElementById("wk-after-placeholder");
  var beforePh = document.getElementById("wk-before-placeholder");

  if (afterFileEl) {
    afterFileEl.addEventListener("change", async function () {
      if (!afterFileEl.files || !afterFileEl.files[0]) return;
      try {
        afterDataUrl = await compressToDataUrl(afterFileEl.files[0]);
        afterPreview.src = afterDataUrl;
        afterPreview.hidden = false;
        afterPh.hidden = true;
      } catch (err) {
        window.alert(err.message || "照片處理失敗");
      }
    });
  }

  if (beforeFileEl) {
    beforeFileEl.addEventListener("change", async function () {
      if (!beforeFileEl.files || !beforeFileEl.files[0]) return;
      try {
        beforeDataUrl = await compressToDataUrl(beforeFileEl.files[0]);
        beforePreview.src = beforeDataUrl;
        beforePreview.hidden = false;
        beforePh.hidden = true;
      } catch (err) {
        window.alert(err.message || "照片處理失敗");
      }
    });
  }

  async function loadDispatch() {
    if (!token) {
      showError("缺少派工單驗證碼，請從 LINE 點擊完整的派工單連結開啟。");
      return;
    }

    try {
      var res = await fetch(CFG.dispatchApiUrl, {
        method: "POST",
        headers: {
          apikey: CFG.supabasePublishableKey,
          "Content-Type": "application/json"
        },
        body: JSON.stringify({ action: "get_dispatch", token: token })
      });
      var data = await res.json().catch(function () {
        return {};
      });

      if (!res.ok || !data.ok || !data.dispatch) {
        showError(data.error || "無法讀取派工單，請確認網路連線或請後台重新傳送連結。");
        return;
      }

      var d = data.dispatch;
      loadingEl.hidden = true;
      contentEl.hidden = false;

      var stTag = document.getElementById("dp-status-tag");
      if (d.status === "completed") {
        stTag.textContent = "已回報完工";
        stTag.className = "order-status-tag order-status-tag--completed";
      } else {
        stTag.textContent = "待施作／現勘";
      }

      document.getElementById("dp-time").textContent = formatTime(d.created_at);
      document.getElementById("dp-location").textContent = d.location || "";

      var cleanTel = String(d.contact_phone || "").replace(/[^\d+]/g, "");
      var callBtn = document.getElementById("dp-call-btn");
      callBtn.href = "tel:" + cleanTel;
      callBtn.textContent = "撥打 " + (d.contact_phone || "");

      var mapBtn = document.getElementById("dp-map-btn");
      mapBtn.href =
        "https://www.google.com/maps/search/?api=1&query=" +
        encodeURIComponent(d.location || "");

      document.getElementById("dp-services").innerHTML = (d.service_types || [])
        .map(function (s) {
          return '<span class="order-service-chip">' + escapeHtml(s) + "</span>";
        })
        .join("");

      var lines = [];
      if (d.admin_memo) {
        lines.push(
          '<div style="padding:8px 10px;background:#fffbeb;border:1px solid #fcd34d;border-radius:8px;color:#92400e;"><strong>後台交代備註：</strong>' +
            escapeHtml(d.admin_memo) +
            "</div>"
        );
      }
      if (d.access_height || d.hose_distance || d.water_source) {
        var fastTags = [d.access_height, d.hose_distance, d.water_source].filter(Boolean);
        lines.push(
          "<div><strong>出車配裝快篩：</strong>" + escapeHtml(fastTags.join(" ｜ ")) + "</div>"
        );
      }
      if (Array.isArray(d.symptoms) && d.symptoms.length) {
        lines.push(
          "<div><strong>現場堵塞徵兆：</strong>" + escapeHtml(d.symptoms.join("、")) + "</div>"
        );
      }
      if (d.pipe_size_ref) {
        lines.push("<div><strong>目測管徑／深槽：</strong>" + escapeHtml(d.pipe_size_ref) + "</div>");
      }
      if (d.contact_name) {
        lines.push("<div><strong>聯絡人：</strong>" + escapeHtml(d.contact_name) + "</div>");
      }
      if (d.company_tax_id) {
        lines.push(
          '<div><strong>公司報帳統編：</strong><span class="mono">' +
            escapeHtml(d.company_tax_id) +
            "</span></div>"
        );
      }
      if (d.site_notes) {
        lines.push("<div><strong>客戶補充描述：</strong>" + escapeHtml(d.site_notes) + "</div>");
      }
      document.getElementById("dp-meta-box").innerHTML =
        lines.join("") || "<div>無額外備註</div>";

      // 照片
      if (Array.isArray(d.signed_photos) && d.signed_photos.length) {
        document.getElementById("dp-photos-wrap").hidden = false;
        document.getElementById("dp-markup-flag").hidden = !d.has_markup;
        var pGrid = document.getElementById("dp-photos-grid");
        pGrid.innerHTML = d.signed_photos
          .map(function (u) {
            return (
              '<div class="order-photo-item" data-zoom="' +
              escapeHtml(u) +
              '"><img src="' +
              escapeHtml(u) +
              '" alt="現場照片" /></div>'
            );
          })
          .join("");
        pGrid.addEventListener("click", function (ev) {
          var box = ev.target.closest("[data-zoom]");
          if (box) {
            lightboxImg.src = box.getAttribute("data-zoom");
            lightboxEl.hidden = false;
          }
        });
      }

      // 短片
      if (d.signed_video) {
        document.getElementById("dp-video-wrap").hidden = false;
        if (d.video_duration_sec) {
          document.getElementById("dp-video-label").textContent =
            "客戶現場排水／反水短片（" + d.video_duration_sec + " 秒）";
        }
        document.getElementById("dp-video-player").src = d.signed_video;
      }

      // 預填既有師傅回報
      if (d.worker_reported_amount !== null && d.worker_reported_amount !== undefined) {
        document.getElementById("wk-amount").value = String(d.worker_reported_amount);
      }
      if (d.worker_report_note) {
        document.getElementById("wk-note").value = d.worker_report_note;
      }
      if (d.worker_after_url) {
        afterPreview.src = d.worker_after_url;
        afterPreview.hidden = false;
        afterPh.hidden = true;
      }
      if (d.worker_before_url) {
        beforePreview.src = d.worker_before_url;
        beforePreview.hidden = false;
        beforePh.hidden = true;
      }
    } catch (_err) {
      showError("網路連線異常，請稍後重整頁面再試。");
    }
  }

  function postWithProgress(url, payload, onPct) {
    return new Promise(function (resolve, reject) {
      var xhr = new XMLHttpRequest();
      xhr.open("POST", url, true);
      xhr.setRequestHeader("apikey", CFG.supabasePublishableKey);
      xhr.setRequestHeader("Content-Type", "application/json");
      xhr.upload.onprogress = function (ev) {
        if (ev.lengthComputable && onPct) {
          onPct(Math.min(98, Math.round((ev.loaded / ev.total) * 100)));
        }
      };
      xhr.onload = function () {
        var json = {};
        try {
          json = JSON.parse(xhr.responseText || "{}");
        } catch (_e) {}
        if (xhr.status >= 200 && xhr.status < 300 && json.ok) {
          if (onPct) onPct(100);
          resolve(json);
        } else {
          reject(new Error(json.error || "HTTP " + xhr.status));
        }
      };
      xhr.onerror = function () {
        reject(new Error("網路連線中斷"));
      };
      xhr.send(JSON.stringify(payload));
    });
  }

  var reportForm = document.getElementById("worker-report-form");
  var reportAlert = document.getElementById("dp-report-alert");
  var wkSubmitBtn = document.getElementById("wk-submit-btn");
  var progWrap = document.getElementById("wk-progress-wrap");
  var progBar = document.getElementById("wk-progress-bar");
  var progPct = document.getElementById("wk-progress-pct");

  if (reportForm) {
    reportForm.addEventListener("submit", async function (e) {
      e.preventDefault();
      reportAlert.hidden = true;
      wkSubmitBtn.disabled = true;
      progWrap.hidden = false;
      progBar.style.width = "5%";
      progPct.textContent = "5%";

      var payload = {
        action: "submit_worker_report",
        token: token,
        after_base64: afterDataUrl || "",
        before_base64: beforeDataUrl || "",
        collected_amount: document.getElementById("wk-amount").value.trim(),
        worker_note: document.getElementById("wk-note").value.trim()
      };

      try {
        await postWithProgress(CFG.dispatchApiUrl, payload, function (pct) {
          progBar.style.width = pct + "%";
          progPct.textContent = pct + "%";
        });

        var stTag = document.getElementById("dp-status-tag");
        stTag.textContent = "已回報完工";
        stTag.className = "order-status-tag order-status-tag--completed";

        reportAlert.className = "adm-alert adm-alert--ok";
        reportAlert.textContent =
          "完工回報已送達後台！阿姨在後台點一下「核准上架」即可把您拍的完工照放到官網。";
        reportAlert.hidden = false;
      } catch (err) {
        reportAlert.className = "adm-alert adm-alert--error";
        reportAlert.textContent = "回傳失敗：" + (err.message || "請檢查收訊後再按一次送出");
        reportAlert.hidden = false;
      } finally {
        wkSubmitBtn.disabled = false;
        setTimeout(function () {
          progWrap.hidden = true;
        }, 1200);
      }
    });
  }

  loadDispatch();
})();
