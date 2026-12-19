/**
 * 嵹基環保清潔工程 — 阿姨手機接單與 10 秒發實績 PWA 邏輯
 */
(function () {
  "use strict";

  var CFG = window.JIANGJI_CONFIG;
  if (!CFG || !window.supabase) {
    return;
  }

  var sb = window.supabase.createClient(CFG.supabaseUrl, CFG.supabasePublishableKey, {
    auth: {
      persistSession: true,
      autoRefreshToken: true,
      storageKey: "jiangji_admin_auth_v1"
    }
  });

  // 註冊 PWA Service Worker
  if ("serviceWorker" in navigator) {
    window.addEventListener("load", function () {
      navigator.serviceWorker.register("./sw.js").catch(function () {});
    });
  }

  // Android / Chrome 一鍵安裝至桌面提示
  var deferredInstallPrompt = null;
  var pwaInstallBtn = document.getElementById("pwa-install-btn");
  window.addEventListener("beforeinstallprompt", function (e) {
    e.preventDefault();
    deferredInstallPrompt = e;
    if (pwaInstallBtn) pwaInstallBtn.hidden = false;
  });

  if (pwaInstallBtn) {
    pwaInstallBtn.addEventListener("click", async function () {
      if (!deferredInstallPrompt) return;
      deferredInstallPrompt.prompt();
      await deferredInstallPrompt.userChoice.catch(function () {});
      deferredInstallPrompt = null;
      pwaInstallBtn.hidden = true;
    });
  }

  function escapeHtml(str) {
    return String(str || "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;")
      .replace(/'/g, "&#39;");
  }

  function resolveAdminPreviewUrl(rawUrl) {
    if (!rawUrl) return "";
    if (/^https?:\/\//i.test(rawUrl) || /^data:/i.test(rawUrl)) return rawUrl;
    return "../" + rawUrl.replace(/^\.?\//, "");
  }

  function formatDateTime(iso) {
    if (!iso) return "";
    var d = new Date(iso);
    if (isNaN(d.getTime())) return iso;
    var mm = String(d.getMonth() + 1).padStart(2, "0");
    var dd = String(d.getDate()).padStart(2, "0");
    var hh = String(d.getHours()).padStart(2, "0");
    var mi = String(d.getMinutes()).padStart(2, "0");
    return d.getFullYear() + "/" + mm + "/" + dd + " " + hh + ":" + mi;
  }

  function generateUuid() {
    if (window.crypto && typeof window.crypto.randomUUID === "function") {
      return window.crypto.randomUUID();
    }
    return "xxxxxxxx-xxxx-4xxx-yxxx-xxxxxxxxxxxx".replace(/[xy]/g, function (c) {
      var r = (Math.random() * 16) | 0;
      var v = c === "x" ? r : (r & 0x3) | 0x8;
      return v.toString(16);
    });
  }

  /* ------------------------------------------------------------------------
     DOM 參照
     ------------------------------------------------------------------------ */
  var loginView = document.getElementById("login-view");
  var appView = document.getElementById("app-view");
  var tabbar = document.getElementById("adm-tabbar");
  var loginForm = document.getElementById("login-form");
  var loginAccountInput = document.getElementById("login-account");
  var loginPasswordInput = document.getElementById("login-password");
  var loginError = document.getElementById("login-error");
  var loginSubmitBtn = document.getElementById("login-submit-btn");
  var togglePwdBtn = document.getElementById("toggle-pwd-btn");

  var ordersListEl = document.getElementById("orders-list");
  var ordersFeedbackEl = document.getElementById("orders-feedback");
  var pendingPillCountEl = document.getElementById("pending-pill-count");
  var navPendingBadgeEl = document.getElementById("nav-pending-badge");
  var searchInputEl = document.getElementById("order-search-input");
  var refreshOrdersBtn = document.getElementById("refresh-orders-btn");

  var lightboxEl = document.getElementById("img-lightbox");
  var lightboxImg = document.getElementById("img-lightbox-target");
  var lightboxClose = document.getElementById("img-lightbox-close");

  var allOrders = [];
  var signedUrlMap = {};
  var activeStatusFilter = "all";
  var searchKeyword = "";

  /* ------------------------------------------------------------------------
     1. 登入驗證與管理員白名單檢查
     ------------------------------------------------------------------------ */
  if (togglePwdBtn && loginPasswordInput) {
    togglePwdBtn.addEventListener("click", function () {
      var isPwd = loginPasswordInput.type === "password";
      loginPasswordInput.type = isPwd ? "text" : "password";
      togglePwdBtn.textContent = isPwd ? "隱藏" : "顯示";
    });
  }

  function normalizeAccountToEmail(raw) {
    var val = String(raw || "").trim();
    if (val.indexOf("@") !== -1) return val;
    return CFG.adminFallbackEmail || "admin@jiangji-eng.com";
  }

  async function verifyIsAdmin() {
    var res = await sb.from("admin_users").select("user_id").maybeSingle();
    return Boolean(!res.error && res.data && res.data.user_id);
  }

  function showLoggedOut(errMessage) {
    appView.hidden = true;
    tabbar.hidden = true;
    loginView.hidden = false;
    if (errMessage) {
      loginError.textContent = errMessage;
      loginError.hidden = false;
    } else {
      loginError.hidden = true;
    }
  }

  async function enterAdminApp() {
    var ok = await verifyIsAdmin();
    if (!ok) {
      await sb.auth.signOut();
      showLoggedOut("此帳號無管理員權限。");
      return;
    }
    loginView.hidden = true;
    appView.hidden = false;
    tabbar.hidden = false;
    await Promise.all([loadOrders(), loadPortfolioCases()]);
  }

  if (loginForm) {
    loginForm.addEventListener("submit", async function (e) {
      e.preventDefault();
      loginError.hidden = true;
      var email = normalizeAccountToEmail(loginAccountInput.value);
      var password = loginPasswordInput.value;

      loginSubmitBtn.disabled = true;
      loginSubmitBtn.textContent = "登入驗證中...";

      var res = await sb.auth.signInWithPassword({ email: email, password: password });
      loginSubmitBtn.disabled = false;
      loginSubmitBtn.textContent = "登入接單後台";

      if (res.error) {
        loginError.textContent = "帳號或密碼不正確，請確認後再試。";
        loginError.hidden = false;
        return;
      }

      loginPasswordInput.value = "";
      await enterAdminApp();
    });
  }

  // 啟動時檢查既有登入 Session
  (async function initAuth() {
    initPortfolioFormOptions();
    var sessRes = await sb.auth.getSession();
    if (sessRes.data && sessRes.data.session) {
      await enterAdminApp();
    } else {
      showLoggedOut("");
    }
  })();

  /* ------------------------------------------------------------------------
     2. 底部分頁切換 & 照片放大檢視
     ------------------------------------------------------------------------ */
  document.querySelectorAll("[data-adm-tab]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var targetId = btn.getAttribute("data-adm-tab");
      document.querySelectorAll("[data-adm-tab]").forEach(function (b) {
        b.classList.toggle("is-active", b === btn);
      });
      ["tab-orders", "tab-portfolio", "tab-settings"].forEach(function (secId) {
        var el = document.getElementById(secId);
        if (el) el.hidden = secId !== targetId;
      });
      window.scrollTo({ top: 0, behavior: "smooth" });
    });
  });

  function openLightbox(src) {
    if (!lightboxEl || !lightboxImg || !src) return;
    lightboxImg.src = src;
    lightboxEl.hidden = false;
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

  /* ------------------------------------------------------------------------
     3. 接單看板：讀取、批次簽章媒體網址、狀態切換、報價紀錄
     ------------------------------------------------------------------------ */
  var STATUS_LABELS = {
    pending: "待回電",
    scheduled: "已約現勘",
    completed: "已完工收款",
    archived: "已封存"
  };

  function showOrdersFeedback(msg) {
    if (!ordersFeedbackEl) return;
    ordersFeedbackEl.textContent = msg;
    ordersFeedbackEl.hidden = false;
    setTimeout(function () {
      ordersFeedbackEl.hidden = true;
    }, 2600);
  }

  function updatePendingBadges() {
    var pendingCount = allOrders.filter(function (o) {
      return o.status === "pending";
    }).length;

    if (pendingPillCountEl) {
      pendingPillCountEl.textContent = pendingCount ? "(" + pendingCount + ")" : "";
    }
    if (navPendingBadgeEl) {
      navPendingBadgeEl.textContent = String(pendingCount);
      navPendingBadgeEl.hidden = pendingCount === 0;
    }
  }

  async function batchSignOrderMedia(orders) {
    var pathsToSign = [];
    orders.forEach(function (o) {
      if (Array.isArray(o.photo_paths)) {
        o.photo_paths.forEach(function (p) {
          if (p && !signedUrlMap[p]) pathsToSign.push(p);
        });
      }
      if (o.video_path && !signedUrlMap[o.video_path]) {
        pathsToSign.push(o.video_path);
      }
    });

    if (!pathsToSign.length) return;
    var res = await sb.storage.from(CFG.orderMediaBucket).createSignedUrls(pathsToSign, 3600);
    if (!res.error && Array.isArray(res.data)) {
      res.data.forEach(function (entry) {
        if (entry && entry.path && entry.signedUrl) {
          signedUrlMap[entry.path] = entry.signedUrl;
        }
      });
    }
  }

  function renderOrders() {
    if (!ordersListEl) return;
    updatePendingBadges();

    var kw = searchKeyword.toLowerCase();
    var filtered = allOrders.filter(function (o) {
      if (activeStatusFilter === "all") {
        if (o.status === "archived" && !kw) return false;
      } else if (o.status !== activeStatusFilter) {
        return false;
      }

      if (!kw) return true;
      var haystack = [
        o.contact_phone,
        o.contact_name,
        o.company_tax_id,
        o.location,
        (o.service_types || []).join(" "),
        o.site_notes,
        o.admin_memo
      ]
        .join(" ")
        .toLowerCase();
      return haystack.indexOf(kw) !== -1;
    });

    if (!filtered.length) {
      ordersListEl.innerHTML =
        '<div class="panel-card" style="text-align:center;color:#475569;">目前此分類沒有工單紀錄。</div>';
      return;
    }

    ordersListEl.innerHTML = filtered
      .map(function (o) {
        var st = o.status || "pending";
        var stLabel = STATUS_LABELS[st] || st;
        var cleanTel = String(o.contact_phone || "").replace(/[^\d+]/g, "");
        var servicesHtml = (o.service_types || [])
          .map(function (s) {
            return '<span class="order-service-chip">' + escapeHtml(s) + "</span>";
          })
          .join("");

        var metaLines = [];
        if (o.contact_name) {
          metaLines.push("<div><strong>聯絡人：</strong>" + escapeHtml(o.contact_name) + "</div>");
        }
        if (o.company_tax_id) {
          metaLines.push(
            '<div><strong>公司報帳統編：</strong><span class="mono">' +
              escapeHtml(o.company_tax_id) +
              "</span></div>"
          );
        }
        if (o.pipe_size_ref) {
          metaLines.push(
            "<div><strong>目測管徑／規模：</strong>" + escapeHtml(o.pipe_size_ref) + "</div>"
          );
        }
        if (o.site_type) {
          metaLines.push("<div><strong>場域類型：</strong>" + escapeHtml(o.site_type) + "</div>");
        }
        if (o.site_notes) {
          metaLines.push("<div><strong>客戶描述：</strong>" + escapeHtml(o.site_notes) + "</div>");
        }

        // 照片與短片
        var photosHtml = "";
        if (Array.isArray(o.photo_paths) && o.photo_paths.length) {
          var thumbs = o.photo_paths
            .map(function (p) {
              var sUrl = signedUrlMap[p] || "";
              if (!sUrl) return "";
              return (
                '<div class="order-photo-item" data-zoom-src="' +
                escapeHtml(sUrl) +
                '">' +
                '  <img src="' +
                escapeHtml(sUrl) +
                '" alt="客戶上傳現場照片" loading="lazy" />' +
                "</div>"
              );
            })
            .join("");

          if (thumbs) {
            photosHtml =
              '<div class="order-media-section">' +
              '  <div class="order-media-label">現場照片（點圖可全螢幕放大）' +
              (o.has_markup ? '<span class="markup-flag">含客戶紅圈標註</span>' : "") +
              "  </div>" +
              '  <div class="order-photos-grid">' +
              thumbs +
              "</div>" +
              "</div>";
          }
        }

        var videoHtml = "";
        if (o.video_path && signedUrlMap[o.video_path]) {
          var durNote = o.video_duration_sec ? "（" + o.video_duration_sec + " 秒）" : "";
          videoHtml =
            '<div class="order-media-section">' +
            '  <div class="order-media-label">現場排水／反水短片' +
            escapeHtml(durNote) +
            "</div>" +
            '  <video class="order-video-player" src="' +
            escapeHtml(signedUrlMap[o.video_path]) +
            '" controls playsinline preload="metadata"></video>' +
            "</div>";
        }

        var stateButtonsHtml = ["pending", "scheduled", "completed", "archived"]
          .map(function (code) {
            var shortTxt =
              code === "pending"
                ? "待回電"
                : code === "scheduled"
                ? "已約現勘"
                : code === "completed"
                ? "已完工"
                : "封存";
            return (
              '<button type="button" class="order-state-btn' +
              (st === code ? " is-current" : "") +
              '" data-order-id="' +
              escapeHtml(o.id) +
              '" data-set-status="' +
              code +
              '">' +
              shortTxt +
              "</button>"
            );
          })
          .join("");

        var quotedVal =
          o.quoted_amount !== null && o.quoted_amount !== undefined ? String(o.quoted_amount) : "";

        return (
          '<article class="order-card order-card--' +
          escapeHtml(st) +
          '">' +
          '  <div class="order-card__head">' +
          '    <span class="order-status-tag order-status-tag--' +
          escapeHtml(st) +
          '">' +
          escapeHtml(stLabel) +
          "</span>" +
          '    <time class="order-time mono">' +
          escapeHtml(formatDateTime(o.created_at)) +
          "</time>" +
          "  </div>" +
          '  <h3 class="order-location">' +
          escapeHtml(o.location) +
          "</h3>" +
          '  <div class="order-services">' +
          servicesHtml +
          "</div>" +
          '  <a class="order-call-btn mono" href="tel:' +
          escapeHtml(cleanTel) +
          '">一鍵回撥 ' +
          escapeHtml(o.contact_phone) +
          "</a>" +
          (metaLines.length
            ? '<div class="order-meta-box">' + metaLines.join("") + "</div>"
            : "") +
          photosHtml +
          videoHtml +
          '  <div class="order-manage-box">' +
          '    <div class="order-status-actions">' +
          stateButtonsHtml +
          "</div>" +
          '    <div class="order-memo-grid">' +
          '      <input type="number" class="adm-input mono" data-amount-for="' +
          escapeHtml(o.id) +
          '" placeholder="報價/實收金額$" value="' +
          escapeHtml(quotedVal) +
          '" />' +
          '      <input type="text" class="adm-input" data-memo-for="' +
          escapeHtml(o.id) +
          '" placeholder="師傅備註（如：週三早上9點現勘）" value="' +
          escapeHtml(o.admin_memo || "") +
          '" />' +
          "    </div>" +
          '    <div class="order-foot-actions">' +
          '      <div style="display:flex;gap:8px;flex-wrap:wrap;">' +
          '        <button type="button" class="mini-btn mini-btn--danger" data-delete-order="' +
          escapeHtml(o.id) +
          '">刪除</button>' +
          '        <button type="button" class="mini-btn" style="border-color:#06c755;color:#047857;background:#ecfdf5;" data-share-order="' +
          escapeHtml(o.id) +
          '">轉傳師傅 LINE</button>' +
          "      </div>" +
          '      <button type="button" class="adm-btn adm-btn--primary" style="min-height:42px;padding:8px 16px;font-size:14.5px;" data-save-memo="' +
          escapeHtml(o.id) +
          '">儲存金額與備註</button>' +
          "    </div>" +
          "  </div>" +
          "</article>"
        );
      })
      .join("");
  }

  async function loadOrders() {
    if (!ordersListEl) return;
    var res = await sb
      .from("service_orders")
      .select("*")
      .order("created_at", { ascending: false })
      .limit(100);

    if (res.error) {
      ordersListEl.innerHTML =
        '<div class="adm-alert adm-alert--error">讀取工單失敗，請點擊「重整」再試。</div>';
      return;
    }

    allOrders = res.data || [];
    await batchSignOrderMedia(allOrders);
    renderOrders();
  }

  // 事件委派：照片放大、狀態切換、儲存備註、刪除工單
  if (ordersListEl) {
    ordersListEl.addEventListener("click", async function (e) {
      var zoomBox = e.target.closest("[data-zoom-src]");
      if (zoomBox) {
        openLightbox(zoomBox.getAttribute("data-zoom-src"));
        return;
      }

      var statusBtn = e.target.closest("[data-set-status]");
      if (statusBtn) {
        var orderId = statusBtn.getAttribute("data-order-id");
        var newStatus = statusBtn.getAttribute("data-set-status");
        statusBtn.disabled = true;
        var upRes = await sb
          .from("service_orders")
          .update({ status: newStatus, updated_at: new Date().toISOString() })
          .eq("id", orderId);
        statusBtn.disabled = false;

        if (!upRes.error) {
          var target = allOrders.find(function (x) {
            return x.id === orderId;
          });
          if (target) target.status = newStatus;
          renderOrders();
          showOrdersFeedback("已更新工單狀態為「" + (STATUS_LABELS[newStatus] || newStatus) + "」");
        }
        return;
      }

      var saveBtn = e.target.closest("[data-save-memo]");
      if (saveBtn) {
        var idToSave = saveBtn.getAttribute("data-save-memo");
        var amtInput = ordersListEl.querySelector('[data-amount-for="' + idToSave + '"]');
        var memoInput = ordersListEl.querySelector('[data-memo-for="' + idToSave + '"]');
        var rawAmt = amtInput ? amtInput.value.trim() : "";
        var parsedAmt = rawAmt === "" ? null : Number(rawAmt);
        var memoVal = memoInput ? memoInput.value.trim() : "";

        saveBtn.disabled = true;
        saveBtn.textContent = "儲存中...";
        var memoRes = await sb
          .from("service_orders")
          .update({
            quoted_amount: Number.isFinite(parsedAmt) ? parsedAmt : null,
            admin_memo: memoVal,
            updated_at: new Date().toISOString()
          })
          .eq("id", idToSave);
        saveBtn.disabled = false;
        saveBtn.textContent = "儲存金額與備註";

        if (!memoRes.error) {
          var item = allOrders.find(function (x) {
            return x.id === idToSave;
          });
          if (item) {
            item.quoted_amount = Number.isFinite(parsedAmt) ? parsedAmt : null;
            item.admin_memo = memoVal;
          }
          showOrdersFeedback("已儲存報價金額與師傅備註！");
        }
        return;
      }

      var shareBtn = e.target.closest("[data-share-order]");
      if (shareBtn) {
        var sId = shareBtn.getAttribute("data-share-order");
        var sOrder = allOrders.find(function (x) {
          return x.id === sId;
        });
        if (!sOrder) return;
        var shareLines = [
          "【嵹基派工單】" + sOrder.location,
          "電話：" + sOrder.contact_phone,
          "工項：" + (sOrder.service_types || []).join("、")
        ];
        if (sOrder.contact_name) shareLines.push("聯絡人：" + sOrder.contact_name);
        if (sOrder.pipe_size_ref) shareLines.push("規模：" + sOrder.pipe_size_ref);
        if (sOrder.site_notes) shareLines.push("客戶描述：" + sOrder.site_notes);
        if (sOrder.admin_memo) shareLines.push("師傅備註：" + sOrder.admin_memo);
        if (Array.isArray(sOrder.photo_paths) && sOrder.photo_paths.length) {
          sOrder.photo_paths.forEach(function (p, i) {
            if (signedUrlMap[p]) shareLines.push("現場照" + (i + 1) + "：" + signedUrlMap[p]);
          });
        }
        if (sOrder.video_path && signedUrlMap[sOrder.video_path]) {
          shareLines.push("現場短片：" + signedUrlMap[sOrder.video_path]);
        }
        var shareText = shareLines.join("\n");
        if (navigator.share) {
          navigator.share({ title: "嵹基派工單", text: shareText }).catch(function () {});
        } else if (navigator.clipboard) {
          await navigator.clipboard.writeText(shareText);
          showOrdersFeedback("已複製派工摘要（含照片短片連結），可直接貼到師傅 LINE 群組！");
        }
        return;
      }

      var delBtn = e.target.closest("[data-delete-order]");
      if (delBtn) {
        var delId = delBtn.getAttribute("data-delete-order");
        if (!window.confirm("確定要永久刪除此筆工單與附帶照片／短片嗎？")) return;
        var found = allOrders.find(function (x) {
          return x.id === delId;
        });
        if (found) {
          var mediaToRemove = [].concat(found.photo_paths || []);
          if (found.video_path) mediaToRemove.push(found.video_path);
          if (mediaToRemove.length) {
            await sb.storage.from(CFG.orderMediaBucket).remove(mediaToRemove);
          }
        }
        var dRes = await sb.from("service_orders").delete().eq("id", delId);
        if (!dRes.error) {
          allOrders = allOrders.filter(function (x) {
            return x.id !== delId;
          });
          renderOrders();
          showOrdersFeedback("已刪除此筆工單。");
        }
      }
    });
  }

  document.querySelectorAll("[data-status-filter]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      activeStatusFilter = btn.getAttribute("data-status-filter") || "all";
      document.querySelectorAll("[data-status-filter]").forEach(function (b) {
        b.classList.toggle("is-active", b === btn);
      });
      renderOrders();
    });
  });

  if (searchInputEl) {
    searchInputEl.addEventListener("input", function () {
      searchKeyword = searchInputEl.value.trim();
      renderOrders();
    });
  }

  if (refreshOrdersBtn) {
    refreshOrdersBtn.addEventListener("click", async function () {
      refreshOrdersBtn.disabled = true;
      refreshOrdersBtn.textContent = "載入中";
      await loadOrders();
      refreshOrdersBtn.disabled = false;
      refreshOrdersBtn.textContent = "重整";
    });
  }

  document.addEventListener("visibilitychange", function () {
    if (document.visibilityState === "visible" && !appView.hidden) {
      loadOrders();
    }
  });

  /* ------------------------------------------------------------------------
     4. 10 秒發工地實績：自動壓縮照片、一鍵產生標題、發布同步首頁與 18 地區頁
     ------------------------------------------------------------------------ */
  var areaSelectEl = document.getElementById("case-area-select");
  var serviceRadiosEl = document.getElementById("case-service-radios");
  var afterFileEl = document.getElementById("case-after-file");
  var beforeFileEl = document.getElementById("case-before-file");
  var afterPreviewImg = document.getElementById("after-preview-img");
  var beforePreviewImg = document.getElementById("before-preview-img");
  var afterPlaceholder = document.getElementById("after-upload-placeholder");
  var beforePlaceholder = document.getElementById("before-upload-placeholder");
  var caseTitleEl = document.getElementById("case-title");
  var caseSummaryEl = document.getElementById("case-summary");
  var caseDateEl = document.getElementById("case-date");
  var autoFillTitleBtn = document.getElementById("auto-fill-title-btn");
  var publishForm = document.getElementById("publish-case-form");
  var pubSubmitBtn = document.getElementById("pub-submit-btn");
  var pubAlertEl = document.getElementById("pub-alert");
  var caseAdminListEl = document.getElementById("case-admin-list");

  var compressedAfterBlob = null;
  var compressedBeforeBlob = null;

  function initPortfolioFormOptions() {
    if (areaSelectEl && Array.isArray(CFG.areas)) {
      var groups = { 嘉義: [], 台南: [], 高雄: [] };
      CFG.areas.forEach(function (a) {
        if (!groups[a.region]) groups[a.region] = [];
        groups[a.region].push(a);
      });
      areaSelectEl.innerHTML = Object.keys(groups)
        .map(function (reg) {
          var opts = groups[reg]
            .map(function (a) {
              return (
                '<option value="' +
                escapeHtml(a.slug) +
                '" data-region="' +
                escapeHtml(a.region) +
                '" data-label="' +
                escapeHtml(a.label) +
                '">' +
                escapeHtml(a.label) +
                "</option>"
              );
            })
            .join("");
          return '<optgroup label="' + reg + '地區">' + opts + "</optgroup>";
        })
        .join("");
    }

    if (serviceRadiosEl && Array.isArray(CFG.serviceItems)) {
      var coreServices = CFG.serviceItems.filter(function (s) {
        return s !== "其他專案";
      });
      serviceRadiosEl.innerHTML = coreServices
        .map(function (s, idx) {
          return (
            '<label class="service-radio-pill">' +
            '  <input type="radio" name="caseServiceTag" value="' +
            escapeHtml(s) +
            '" ' +
            (idx === 0 ? "checked" : "") +
            " />" +
            "  <span>" +
            escapeHtml(s) +
            "</span>" +
            "</label>"
          );
        })
        .join("");
    }

    if (caseDateEl) {
      var now = new Date();
      caseDateEl.value =
        now.getFullYear() +
        "-" +
        String(now.getMonth() + 1).padStart(2, "0") +
        "-" +
        String(now.getDate()).padStart(2, "0");
    }
  }

  function compressPortfolioPhoto(file) {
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
          var previewUrl = canvas.toDataURL("image/jpeg", 0.84);
          canvas.toBlob(
            function (blob) {
              if (!blob) reject(new Error("壓縮失敗"));
              else resolve({ blob: blob, previewUrl: previewUrl });
            },
            "image/jpeg",
            0.84
          );
        };
        img.src = ev.target.result;
      };
      reader.readAsDataURL(file);
    });
  }

  if (afterFileEl) {
    afterFileEl.addEventListener("change", async function () {
      if (!afterFileEl.files || !afterFileEl.files[0]) return;
      try {
        var res = await compressPortfolioPhoto(afterFileEl.files[0]);
        compressedAfterBlob = res.blob;
        afterPreviewImg.src = res.previewUrl;
        afterPreviewImg.hidden = false;
        afterPlaceholder.hidden = true;
      } catch (err) {
        window.alert(err.message || "照片處理失敗");
      }
    });
  }

  if (beforeFileEl) {
    beforeFileEl.addEventListener("change", async function () {
      if (!beforeFileEl.files || !beforeFileEl.files[0]) return;
      try {
        var res = await compressPortfolioPhoto(beforeFileEl.files[0]);
        compressedBeforeBlob = res.blob;
        beforePreviewImg.src = res.previewUrl;
        beforePreviewImg.hidden = false;
        beforePlaceholder.hidden = true;
      } catch (err) {
        window.alert(err.message || "照片處理失敗");
      }
    });
  }

  if (autoFillTitleBtn) {
    autoFillTitleBtn.addEventListener("click", function () {
      var opt = areaSelectEl.options[areaSelectEl.selectedIndex];
      var areaLabel = opt ? opt.getAttribute("data-label") : "";
      var checkedRadio = document.querySelector('input[name="caseServiceTag"]:checked');
      var serviceTag = checkedRadio ? checkedRadio.value : "專業清淤疏通";
      caseTitleEl.value = areaLabel + "｜" + serviceTag + "現場完工實錄";
      caseTitleEl.focus();
    });
  }

  function showPubAlert(msg, isError) {
    if (!pubAlertEl) return;
    pubAlertEl.textContent = msg;
    pubAlertEl.className = "adm-alert " + (isError ? "adm-alert--error" : "adm-alert--ok");
    pubAlertEl.hidden = false;
  }

  if (publishForm) {
    publishForm.addEventListener("submit", async function (e) {
      e.preventDefault();
      pubAlertEl.hidden = true;

      if (!compressedAfterBlob) {
        showPubAlert("請先拍或選擇一張「完工照片」！", true);
        return;
      }

      var titleVal = caseTitleEl.value.trim();
      if (titleVal.length < 3) {
        showPubAlert("請輸入簡短實績標題（或點擊「自動帶入標題」）。", true);
        caseTitleEl.focus();
        return;
      }

      var opt = areaSelectEl.options[areaSelectEl.selectedIndex];
      var areaSlug = opt ? opt.value : "tainan-yongkang";
      var region = opt ? opt.getAttribute("data-region") : "台南";
      var areaLabel = opt ? opt.getAttribute("data-label") : "台南永康";
      var checkedRadio = document.querySelector('input[name="caseServiceTag"]:checked');
      var serviceTag = checkedRadio ? checkedRadio.value : "污水管線清洗／水刀通管";

      pubSubmitBtn.disabled = true;
      pubSubmitBtn.textContent = "正在上傳照片並同步官網...";

      try {
        var now = new Date();
        var ym = now.getFullYear() + "-" + String(now.getMonth() + 1).padStart(2, "0");
        var uid = generateUuid();

        var afterPath = "cases/" + ym + "/" + uid + "_after.jpg";
        var upAfter = await sb.storage
          .from(CFG.portfolioMediaBucket)
          .upload(afterPath, compressedAfterBlob, {
            contentType: "image/jpeg",
            upsert: false
          });
        if (upAfter.error) throw upAfter.error;
        var afterPublicUrl = sb.storage.from(CFG.portfolioMediaBucket).getPublicUrl(afterPath)
          .data.publicUrl;

        var beforePublicUrl = "";
        if (compressedBeforeBlob) {
          var beforePath = "cases/" + ym + "/" + uid + "_before.jpg";
          var upBefore = await sb.storage
            .from(CFG.portfolioMediaBucket)
            .upload(beforePath, compressedBeforeBlob, {
              contentType: "image/jpeg",
              upsert: false
            });
          if (upBefore.error) throw upBefore.error;
          beforePublicUrl = sb.storage.from(CFG.portfolioMediaBucket).getPublicUrl(beforePath)
            .data.publicUrl;
        }

        var insRes = await sb.from("portfolio_cases").insert({
          work_date: caseDateEl.value || now.toISOString().slice(0, 10),
          region: region,
          area_slug: areaSlug,
          area_label: areaLabel,
          service_tag: serviceTag,
          title: titleVal,
          summary: caseSummaryEl.value.trim(),
          before_image_url: beforePublicUrl,
          after_image_url: afterPublicUrl,
          is_published: true
        });

        if (insRes.error) throw insRes.error;

        // 重置表單
        compressedAfterBlob = null;
        compressedBeforeBlob = null;
        afterFileEl.value = "";
        beforeFileEl.value = "";
        afterPreviewImg.hidden = true;
        beforePreviewImg.hidden = true;
        afterPlaceholder.hidden = false;
        beforePlaceholder.hidden = false;
        caseTitleEl.value = "";
        caseSummaryEl.value = "";

        showPubAlert("發布成功！官網首頁與「" + areaLabel + "」地區專頁已即時同步顯示。", false);
        await loadPortfolioCases();
      } catch (err) {
        showPubAlert("發布失敗：" + (err.message || "請檢查網路連線後重試"), true);
      } finally {
        pubSubmitBtn.disabled = false;
        pubSubmitBtn.textContent = "立即發布上官網（首頁＋地區頁同步）";
      }
    });
  }

  async function loadPortfolioCases() {
    if (!caseAdminListEl) return;
    var res = await sb
      .from("portfolio_cases")
      .select("*")
      .order("work_date", { ascending: false })
      .order("id", { ascending: false });

    if (res.error || !Array.isArray(res.data)) return;

    if (!res.data.length) {
      caseAdminListEl.innerHTML = '<div style="color:#475569;">目前尚無實績。</div>';
      return;
    }

    caseAdminListEl.innerHTML = res.data
      .map(function (c) {
        var imgUrl = escapeHtml(resolveAdminPreviewUrl(c.after_image_url));
        var stateTxt = c.is_published ? "公開中" : "已隱藏";
        return (
          '<div class="case-admin-item">' +
          '  <img src="' +
          imgUrl +
          '" alt="" loading="lazy" />' +
          "  <div>" +
          '    <div style="font-size:12.5px;color:#0066b8;font-weight:800;">' +
          escapeHtml(c.area_label) +
          " · " +
          escapeHtml(c.service_tag) +
          " (" +
          stateTxt +
          ")</div>" +
          '    <div class="case-admin-item__title">' +
          escapeHtml(c.title) +
          "</div>" +
          '    <div class="case-admin-item__btns">' +
          '      <button type="button" class="mini-btn" data-toggle-case="' +
          c.id +
          '" data-next-pub="' +
          String(!c.is_published) +
          '">' +
          (c.is_published ? "暫時隱藏" : "重新公開") +
          "</button>" +
          '      <button type="button" class="mini-btn mini-btn--danger" data-delete-case="' +
          c.id +
          '">刪除</button>' +
          "    </div>" +
          "  </div>" +
          "</div>"
        );
      })
      .join("");
  }

  if (caseAdminListEl) {
    caseAdminListEl.addEventListener("click", async function (e) {
      var togBtn = e.target.closest("[data-toggle-case]");
      if (togBtn) {
        var cid = Number(togBtn.getAttribute("data-toggle-case"));
        var nextPub = togBtn.getAttribute("data-next-pub") === "true";
        await sb.from("portfolio_cases").update({ is_published: nextPub }).eq("id", cid);
        await loadPortfolioCases();
        return;
      }

      var delCaseBtn = e.target.closest("[data-delete-case]");
      if (delCaseBtn) {
        var delCid = Number(delCaseBtn.getAttribute("data-delete-case"));
        if (!window.confirm("確定要從官網刪除此筆實績嗎？")) return;
        await sb.from("portfolio_cases").delete().eq("id", delCid);
        await loadPortfolioCases();
      }
    });
  }

  /* ------------------------------------------------------------------------
     5. 修改密碼與登出
     ------------------------------------------------------------------------ */
  var changePwdForm = document.getElementById("change-pwd-form");
  var newPwdInput = document.getElementById("new-password");
  var pwdChangeAlert = document.getElementById("pwd-change-alert");
  var savePwdBtn = document.getElementById("save-pwd-btn");
  var logoutBtn = document.getElementById("logout-btn");

  if (changePwdForm) {
    changePwdForm.addEventListener("submit", async function (e) {
      e.preventDefault();
      pwdChangeAlert.hidden = true;
      var newPwd = newPwdInput.value.trim();
      if (newPwd.length < 8) {
        pwdChangeAlert.textContent = "新密碼長度請至少輸入 8 個字元。";
        pwdChangeAlert.className = "adm-alert adm-alert--error";
        pwdChangeAlert.hidden = false;
        return;
      }

      savePwdBtn.disabled = true;
      savePwdBtn.textContent = "更新中...";
      var res = await sb.auth.updateUser({ password: newPwd });
      savePwdBtn.disabled = false;
      savePwdBtn.textContent = "更新密碼";

      if (res.error) {
        pwdChangeAlert.textContent = "密碼更新失敗：" + res.error.message;
        pwdChangeAlert.className = "adm-alert adm-alert--error";
      } else {
        newPwdInput.value = "";
        pwdChangeAlert.textContent = "密碼已成功更新！下次登入請使用新密碼。";
        pwdChangeAlert.className = "adm-alert adm-alert--ok";
      }
      pwdChangeAlert.hidden = false;
    });
  }

  if (logoutBtn) {
    logoutBtn.addEventListener("click", async function () {
      await sb.auth.signOut();
      showLoggedOut("");
    });
  }
})();
