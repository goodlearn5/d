/**
 * 嵹基環保清潔工程 — 阿姨手機接單、鎖屏推播、單一師傅派工審核與老客戶回訪 PWA 邏輯 v2
 */
(function () {
  "use strict";

  var CFG = window.JIANGJI_CONFIG;
  if (!CFG || !window.supabase) return;

  var sb = window.supabase.createClient(CFG.supabaseUrl, CFG.supabasePublishableKey, {
    auth: {
      persistSession: true,
      autoRefreshToken: true,
      storageKey: "jiangji_admin_auth_v1"
    }
  });

  var swRegistration = null;
  if ("serviceWorker" in navigator) {
    window.addEventListener("load", function () {
      navigator.serviceWorker
        .register("./sw.js")
        .then(function (reg) {
          swRegistration = reg;
          refreshPushUiState();
        })
        .catch(function () {});
    });
  }

  // Android / Chrome 一鍵安裝至桌面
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

  function addDaysToToday(days) {
    var d = new Date();
    d.setDate(d.getDate() + days);
    return (
      d.getFullYear() +
      "-" +
      String(d.getMonth() + 1).padStart(2, "0") +
      "-" +
      String(d.getDate()).padStart(2, "0")
    );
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

  function urlBase64ToUint8Array(base64String) {
    var padding = "=".repeat((4 - (base64String.length % 4)) % 4);
    var base64 = (base64String + padding).replace(/-/g, "+").replace(/_/g, "/");
    var rawData = window.atob(base64);
    var outputArray = new Uint8Array(rawData.length);
    for (var i = 0; i < rawData.length; ++i) {
      outputArray[i] = rawData.charCodeAt(i);
    }
    return outputArray;
  }

  // 畫面開啟時新單進件清脆雙響鈴聲
  function playAlertChime() {
    try {
      var AudioCtx = window.AudioContext || window.webkitAudioContext;
      if (!AudioCtx) return;
      var ctx = new AudioCtx();
      [880, 1174.66].forEach(function (freq, i) {
        var osc = ctx.createOscillator();
        var gain = ctx.createGain();
        osc.type = "sine";
        osc.frequency.value = freq;
        gain.gain.setValueAtTime(0.18, ctx.currentTime + i * 0.16);
        gain.gain.exponentialRampToValueAtTime(0.001, ctx.currentTime + i * 0.16 + 0.35);
        osc.connect(gain);
        gain.connect(ctx.destination);
        osc.start(ctx.currentTime + i * 0.16);
        osc.stop(ctx.currentTime + i * 0.16 + 0.36);
      });
    } catch (_e) {}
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
  var navFollowupBadgeEl = document.getElementById("nav-followup-badge");
  var followupTopBannerEl = document.getElementById("followup-top-banner");
  var followupTopTextEl = document.getElementById("followup-top-text");
  var jumpFollowupBtn = document.getElementById("jump-followup-tab-btn");
  var followupListEl = document.getElementById("followup-list");
  var followupFeedbackEl = document.getElementById("followup-feedback");

  var searchInputEl = document.getElementById("order-search-input");
  var refreshOrdersBtn = document.getElementById("refresh-orders-btn");

  var pushEnableBanner = document.getElementById("push-enable-banner");
  var quickEnablePushBtn = document.getElementById("quick-enable-push-btn");
  var settingsEnablePushBtn = document.getElementById("settings-enable-push-btn");
  var testPushBtn = document.getElementById("test-push-btn");
  var pushStatusAlert = document.getElementById("push-status-alert");

  var lightboxEl = document.getElementById("img-lightbox");
  var lightboxImg = document.getElementById("img-lightbox-target");
  var lightboxClose = document.getElementById("img-lightbox-close");

  var allOrders = [];
  var signedUrlMap = {};
  var activeStatusFilter = "all";
  var searchKeyword = "";
  var currentAdminUserId = null;
  var lastKnownPendingIds = null;

  /* ------------------------------------------------------------------------
     1. 登入驗證與管理員檢查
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
    if (!res.error && res.data && res.data.user_id) {
      currentAdminUserId = res.data.user_id;
      return true;
    }
    return false;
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
    refreshPushUiState();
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
     2. Web Push 手機鎖屏響鈴訂閱
     ------------------------------------------------------------------------ */
  function setPushStatusMsg(msg, isError) {
    if (!pushStatusAlert) return;
    pushStatusAlert.textContent = msg;
    pushStatusAlert.className = "adm-alert " + (isError ? "adm-alert--error" : "adm-alert--ok");
    pushStatusAlert.hidden = false;
  }

  async function refreshPushUiState() {
    if (!("PushManager" in window) || !("Notification" in window)) {
      if (pushEnableBanner) pushEnableBanner.hidden = true;
      return;
    }
    try {
      var reg = swRegistration || (await navigator.serviceWorker.ready);
      var sub = await reg.pushManager.getSubscription();
      var isSubscribed = Boolean(sub && Notification.permission === "granted");
      if (pushEnableBanner) pushEnableBanner.hidden = isSubscribed;
      if (settingsEnablePushBtn) {
        settingsEnablePushBtn.textContent = isSubscribed
          ? "✓ 本機已開啟鎖屏推播（點此重新同步）"
          : "開啟本機鎖屏推播通知";
      }
    } catch (_e) {}
  }

  async function subscribeDeviceWebPush() {
    if (!("Notification" in window) || !("serviceWorker" in navigator) || !("PushManager" in window)) {
      setPushStatusMsg(
        "目前瀏覽器未開放推播：iPhone 請先點選 Safari「分享 → 加入主畫面」，再從桌面圖示打開開啟推播。",
        true
      );
      return;
    }

    try {
      var perm = await Notification.requestPermission();
      if (perm !== "granted") {
        setPushStatusMsg("請在瀏覽器權限允許「通知」，才能在鎖屏收到新工單提醒。", true);
        return;
      }

      var reg = swRegistration || (await navigator.serviceWorker.ready);
      var sub = await reg.pushManager.getSubscription();
      if (!sub) {
        sub = await reg.pushManager.subscribe({
          userVisibleOnly: true,
          applicationServerKey: urlBase64ToUint8Array(CFG.vapidPublicKey)
        });
      }

      var subJson = sub.toJSON();
      var p256dh = (subJson.keys && subJson.keys.p256dh) || "";
      var auth = (subJson.keys && subJson.keys.auth) || "";

      var upRes = await sb.from("push_subscriptions").upsert(
        {
          user_id: currentAdminUserId,
          endpoint: sub.endpoint,
          p256dh: p256dh,
          auth: auth,
          device_label: navigator.userAgent.slice(0, 120)
        },
        { onConflict: "endpoint" }
      );

      if (upRes.error) throw upRes.error;

      await refreshPushUiState();
      setPushStatusMsg("已成功開啟本機鎖屏推播！新客報修與師傅完工時將自動跳出通知。", false);
      showOrdersFeedback("已成功開啟本機鎖屏推播通知！");
    } catch (err) {
      setPushStatusMsg("開啟推播失敗：" + (err.message || "請先將後台加入手機主畫面後再試"), true);
    }
  }

  if (quickEnablePushBtn) {
    quickEnablePushBtn.addEventListener("click", subscribeDeviceWebPush);
  }
  if (settingsEnablePushBtn) {
    settingsEnablePushBtn.addEventListener("click", subscribeDeviceWebPush);
  }

  if (testPushBtn) {
    testPushBtn.addEventListener("click", async function () {
      testPushBtn.disabled = true;
      testPushBtn.textContent = "正在發送測試通知...";
      try {
        var sess = await sb.auth.getSession();
        var jwt = sess.data && sess.data.session ? sess.data.session.access_token : "";
        var res = await fetch(CFG.dispatchApiUrl, {
          method: "POST",
          headers: {
            apikey: CFG.supabasePublishableKey,
            "Content-Type": "application/json"
          },
          body: JSON.stringify({ action: "test_push", access_token: jwt })
        });
        var data = await res.json().catch(function () {
          return {};
        });
        if (res.ok && data.ok && data.push && data.push.sent > 0) {
          setPushStatusMsg("測試通知已發送！請查看手機通知列。", false);
        } else {
          setPushStatusMsg("尚未偵測到訂閱裝置，請先點擊上方「開啟本機鎖屏推播通知」。", true);
        }
      } catch (_e) {
        setPushStatusMsg("測試發送失敗，請檢查網路連線。", true);
      } finally {
        testPushBtn.disabled = false;
        testPushBtn.textContent = "發送一則測試通知到手機";
      }
    });
  }

  /* ------------------------------------------------------------------------
     3. 底部分頁切換 & Lightbox
     ------------------------------------------------------------------------ */
  function switchAdminTab(targetId) {
    document.querySelectorAll("[data-adm-tab]").forEach(function (b) {
      b.classList.toggle("is-active", b.getAttribute("data-adm-tab") === targetId);
    });
    ["tab-orders", "tab-followup", "tab-portfolio", "tab-settings"].forEach(function (secId) {
      var el = document.getElementById(secId);
      if (el) el.hidden = secId !== targetId;
    });
    window.scrollTo({ top: 0, behavior: "smooth" });
  }

  document.querySelectorAll("[data-adm-tab]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      switchAdminTab(btn.getAttribute("data-adm-tab"));
    });
  });

  if (jumpFollowupBtn) {
    jumpFollowupBtn.addEventListener("click", function () {
      switchAdminTab("tab-followup");
    });
  }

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
     4. 接單看板、14天長效媒體簽章、單一師傅一鍵派工、完工照一鍵上架、回訪雷達
     ------------------------------------------------------------------------ */
  var STATUS_LABELS = {
    pending: "待回電",
    scheduled: "已派師傅",
    completed: "已完工收款",
    archived: "已封存"
  };

  function showOrdersFeedback(msg) {
    if (!ordersFeedbackEl) return;
    ordersFeedbackEl.textContent = msg;
    ordersFeedbackEl.hidden = false;
    setTimeout(function () {
      ordersFeedbackEl.hidden = true;
    }, 3200);
  }

  function getDueFollowupOrders() {
    var cutoff = addDaysToToday(7); // 到期前 7 天內或已過期
    return allOrders
      .filter(function (o) {
        return o.next_followup_date && o.next_followup_date <= cutoff && o.status !== "archived";
      })
      .sort(function (a, b) {
        return String(a.next_followup_date).localeCompare(String(b.next_followup_date));
      });
  }

  function updateBadgesAndFollowupBanner() {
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

    var dueList = getDueFollowupOrders();
    if (navFollowupBadgeEl) {
      navFollowupBadgeEl.textContent = String(dueList.length);
      navFollowupBadgeEl.hidden = dueList.length === 0;
    }
    if (followupTopBannerEl && followupTopTextEl) {
      if (dueList.length > 0) {
        followupTopTextEl.textContent =
          "有 " + dueList.length + " 位老客戶（截油槽／歲修保養）已屆回訪期！";
        followupTopBannerEl.hidden = false;
      } else {
        followupTopBannerEl.hidden = true;
      }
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
    // 14 天長效簽章（1,209,600 秒），徹底解決隔天出班過期問題
    var res = await sb.storage
      .from(CFG.orderMediaBucket)
      .createSignedUrls(pathsToSign, 14 * 86400);
    if (!res.error && Array.isArray(res.data)) {
      res.data.forEach(function (entry) {
        if (entry && entry.path && entry.signedUrl) {
          signedUrlMap[entry.path] = entry.signedUrl;
        }
      });
    }
  }

  function matchAreaInfoFromOrder(order) {
    var list = CFG.areas || [];
    var bySlugMap = {};
    list.forEach(function (a) {
      bySlugMap[a.slug] = a;
    });
    if (order.area_slug && bySlugMap[order.area_slug]) {
      return bySlugMap[order.area_slug];
    }
    var loc = String(order.location || "");
    for (var i = 0; i < list.length; i++) {
      var shortKey = list[i].label.slice(0, 4).replace(/[（・]/g, "");
      if (shortKey && loc.indexOf(shortKey) !== -1) return list[i];
    }
    if (/台北|臺北|新北|雙北|基隆/.test(loc)) return bySlugMap["taipei-newtaipei"] || list[0];
    if (/桃園|中壢|龜山|觀音|林口|蘆竹/.test(loc)) return bySlugMap["taoyuan-industrial"] || list[0];
    if (/新竹|竹科|竹北|湖口|苗栗|竹南|頭份/.test(loc)) return bySlugMap["hsinchu-miaoli"] || list[0];
    if (/台中|臺中|中科|西屯|大里|太平|神岡|豐原/.test(loc)) return bySlugMap["taichung-industrial"] || list[0];
    if (/彰化|彰濱|南投|雲林|斗六|麥寮/.test(loc)) return bySlugMap["changhua-nantou-yunlin"] || list[0];
    if (/屏東|宜蘭|花蓮|台東|臺東/.test(loc)) return bySlugMap["pingtung-east"] || list[0];
    if (loc.indexOf("嘉義") !== -1) return bySlugMap["chiayi-city"] || list[0];
    if (loc.indexOf("高雄") !== -1) return bySlugMap["kaohsiung-renwu"] || list[0];
    return bySlugMap["tainan-yongkang"] || list[0];
  }

  function renderFollowupTab() {
    if (!followupListEl) return;
    var withFollowup = allOrders
      .filter(function (o) {
        return Boolean(o.next_followup_date) && o.status !== "archived";
      })
      .sort(function (a, b) {
        return String(a.next_followup_date).localeCompare(String(b.next_followup_date));
      });

    if (!withFollowup.length) {
      followupListEl.innerHTML =
        '<div style="text-align:center;color:#475569;padding:18px;">目前尚無設定定期回訪的工單；在接單看板將工單設定「30天／90天／半年／年度保養」後即會自動排程提醒。</div>';
      return;
    }

    var todayStr = addDaysToToday(0);
    var soonStr = addDaysToToday(7);

    followupListEl.innerHTML = withFollowup
      .map(function (o) {
        var isDue = o.next_followup_date <= soonStr;
        var isOverdue = o.next_followup_date <= todayStr;
        var cleanTel = String(o.contact_phone || "").replace(/[^\d+]/g, "");
        var badgeStyle = isOverdue
          ? "background:#fef2f2;color:#dc2626;"
          : isDue
          ? "background:#fffbeb;color:#d97706;"
          : "background:#e0f2fe;color:#0369a1;";
        var badgeTxt = isOverdue
          ? "已到期應回訪：" + o.next_followup_date
          : isDue
          ? "7天內到期：" + o.next_followup_date
          : "預定回訪日：" + o.next_followup_date;

        return (
          '<article class="order-card" style="border-color:' +
          (isDue ? "#f59e0b" : "#cbd5e1") +
          ';">' +
          '  <div class="order-card__head">' +
          '    <span class="order-status-tag" style="' +
          badgeStyle +
          '">' +
          escapeHtml(badgeTxt) +
          "</span>" +
          '    <span class="order-time">週期：每 ' +
          escapeHtml(o.maintenance_cycle_days || 90) +
          " 天</span>" +
          "  </div>" +
          '  <h3 class="order-location">' +
          escapeHtml(o.location) +
          (o.contact_name ? "（" + escapeHtml(o.contact_name) + "）" : "") +
          "</h3>" +
          '  <div class="order-services">' +
          (o.service_types || [])
            .map(function (s) {
              return '<span class="order-service-chip">' + escapeHtml(s) + "</span>";
            })
            .join("") +
          "  </div>" +
          '  <div style="display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-bottom:10px;">' +
          '    <a class="order-call-btn mono" style="margin-bottom:0;font-size:16px;" href="tel:' +
          escapeHtml(cleanTel) +
          '">回撥 ' +
          escapeHtml(o.contact_phone) +
          "</a>" +
          '    <button type="button" class="adm-btn" style="background:#06c755;color:#fff;font-size:15px;" data-copy-followup="' +
          escapeHtml(o.id) +
          '">複製問候開 LINE</button>' +
          "  </div>" +
          '  <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;">' +
          '    <span style="font-size:12.5px;color:#475569;">' +
          (o.last_followup_at ? "上次聯繫：" + escapeHtml(formatDateTime(o.last_followup_at)) : "尚未發送回訪") +
          "</span>" +
          '    <button type="button" class="mini-btn" data-bump-followup="' +
          escapeHtml(o.id) +
          '">✓ 已聯繫（順延下一期）</button>' +
          "  </div>" +
          "</article>"
        );
      })
      .join("");
  }

  function renderOrders() {
    if (!ordersListEl) return;
    updateBadgesAndFollowupBanner();
    renderFollowupTab();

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
        (o.symptoms || []).join(" "),
        o.site_notes,
        o.admin_memo,
        o.worker_report_note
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
        var dispatchLink =
          CFG.baseUrl.replace(/\/$/, "") + "/dispatch/?t=" + encodeURIComponent(o.dispatch_token || "");

        var servicesHtml = (o.service_types || [])
          .map(function (s) {
            return '<span class="order-service-chip">' + escapeHtml(s) + "</span>";
          })
          .join("");

        var metaLines = [];
        var fastTags = [o.access_height, o.hose_distance, o.water_source].filter(Boolean);
        if (fastTags.length) {
          metaLines.push(
            '<div style="color:#004e8f;"><strong>出車配裝快篩：</strong>' +
              escapeHtml(fastTags.join(" ｜ ")) +
              "</div>"
          );
        }
        if (Array.isArray(o.symptoms) && o.symptoms.length) {
          metaLines.push(
            '<div style="color:#b91c1c;"><strong>堵塞聽診徵兆：</strong>' +
              escapeHtml(o.symptoms.join("、")) +
              "</div>"
          );
        }
        if (o.pipe_size_ref) {
          metaLines.push(
            "<div><strong>目測管徑／規模：</strong>" + escapeHtml(o.pipe_size_ref) + "</div>"
          );
        }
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
        if (o.site_type) {
          metaLines.push("<div><strong>場域類型：</strong>" + escapeHtml(o.site_type) + "</div>");
        }
        if (o.site_notes) {
          metaLines.push("<div><strong>客戶描述：</strong>" + escapeHtml(o.site_notes) + "</div>");
        }

        // 客戶照片與短片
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
              '  <div class="order-media-label">客戶現場照（點圖放大）' +
              (o.has_markup ? '<span class="markup-flag">含紅圈標註</span>' : "") +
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
            '  <div class="order-media-label">客戶現場排水／反水短片' +
            escapeHtml(durNote) +
            "</div>" +
            '  <video class="order-video-player" src="' +
            escapeHtml(signedUrlMap[o.video_path]) +
            '" controls playsinline preload="metadata"></video>' +
            "</div>";
        }

        // 師傅現場回傳之完工照審核區塊（一鍵核准上官網）
        var workerReviewHtml = "";
        if (o.worker_after_url || o.worker_report_note || o.worker_reported_amount !== null) {
          var wkPhotos = "";
          if (o.worker_after_url) {
            wkPhotos +=
              '<img src="' +
              escapeHtml(o.worker_after_url) +
              '" data-zoom-src="' +
              escapeHtml(o.worker_after_url) +
              '" alt="師傅回傳完工照" />';
          }
          if (o.worker_before_url) {
            wkPhotos +=
              '<img src="' +
              escapeHtml(o.worker_before_url) +
              '" data-zoom-src="' +
              escapeHtml(o.worker_before_url) +
              '" alt="師傅回傳施作前照" />';
          }

          var approveBtnHtml = "";
          if (o.worker_after_url) {
            approveBtnHtml = o.portfolio_published
              ? '<div style="font-size:14px;font-weight:800;color:#059669;">✓ 已核准發布至官網首頁與地區專頁</div>'
              : '<button type="button" class="adm-btn adm-btn--emerald adm-btn--full" style="min-height:44px;font-size:15px;" data-approve-portfolio="' +
                escapeHtml(o.id) +
                '">一鍵核准上架官網實績（免打字自動同步）</button>';
          }

          workerReviewHtml =
            '<div class="worker-review-box">' +
            '  <div class="worker-review-box__title">師傅已回傳收工紀錄' +
            (o.worker_reported_amount !== null && o.worker_reported_amount !== undefined
              ? "（實收 $" + escapeHtml(o.worker_reported_amount) + "）"
              : "") +
            "</div>" +
            (o.worker_report_note
              ? '<div style="font-size:14px;margin-bottom:8px;color:#0f172a;">師傅簡記：' +
                escapeHtml(o.worker_report_note) +
                "</div>"
              : "") +
            (wkPhotos ? '<div class="worker-review-photos">' + wkPhotos + "</div>" : "") +
            approveBtnHtml +
            "</div>";
        }

        var stateButtonsHtml = ["pending", "scheduled", "completed", "archived"]
          .map(function (code) {
            var shortTxt =
              code === "pending"
                ? "待回電"
                : code === "scheduled"
                ? "已派師傅"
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
        var curCycle = o.maintenance_cycle_days ? String(o.maintenance_cycle_days) : "";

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
          '  <div class="dispatch-bar">' +
          '    <a class="order-call-btn mono" style="margin-bottom:0;font-size:16px;" href="tel:' +
          escapeHtml(cleanTel) +
          '">回撥 ' +
          escapeHtml(o.contact_phone) +
          "</a>" +
          '    <button type="button" class="adm-btn" style="background:#06c755;color:#fff;font-size:15px;padding:10px;" data-dispatch-master="' +
          escapeHtml(o.id) +
          '">傳派工單給師傅 LINE</button>' +
          "  </div>" +
          '  <div style="margin-bottom:12px;font-size:12.5px;color:#475569;display:flex;justify-content:space-between;align-items:center;">' +
          '    <span>師傅免登入連結（圖影 14 天不過期）</span>' +
          '    <a href="' +
          escapeHtml(dispatchLink) +
          '" target="_blank" rel="noopener" style="color:#0066b8;font-weight:800;">預覽師傅畫面 →</a>' +
          "  </div>" +
          (metaLines.length
            ? '<div class="order-meta-box">' + metaLines.join("") + "</div>"
            : "") +
          photosHtml +
          videoHtml +
          workerReviewHtml +
          '  <div class="order-manage-box">' +
          '    <div class="order-status-actions">' +
          stateButtonsHtml +
          "</div>" +
          '    <div class="cycle-row">' +
          '      <label>定期保養回訪提醒：</label>' +
          '      <select class="adm-input" data-cycle-for="' +
          escapeHtml(o.id) +
          '">' +
          '        <option value=""' +
          (curCycle === "" ? " selected" : "") +
          ">不設定（單次工程）</option>" +
          '        <option value="30"' +
          (curCycle === "30" ? " selected" : "") +
          ">30 天後回訪（重油餐飲截油槽）</option>" +
          '        <option value="90"' +
          (curCycle === "90" ? " selected" : "") +
          ">90 天後回訪（每季截油槽保養）</option>" +
          '        <option value="180"' +
          (curCycle === "180" ? " selected" : "") +
          ">半年後回訪（社區污水幹管）</option>" +
          '        <option value="365"' +
          (curCycle === "365" ? " selected" : "") +
          ">一年後回訪（廠區歲修／汛期清淤）</option>" +
          "      </select>" +
          "    </div>" +
          '    <div class="order-memo-grid">' +
          '      <input type="number" class="adm-input mono" data-amount-for="' +
          escapeHtml(o.id) +
          '" placeholder="報價/實收金額$" value="' +
          escapeHtml(quotedVal) +
          '" />' +
          '      <input type="text" class="adm-input" data-memo-for="' +
          escapeHtml(o.id) +
          '" placeholder="交代師傅備註（如：明早9點到場）" value="' +
          escapeHtml(o.admin_memo || "") +
          '" />' +
          "    </div>" +
          '    <div class="order-foot-actions">' +
          '      <button type="button" class="mini-btn mini-btn--danger" data-delete-order="' +
          escapeHtml(o.id) +
          '">刪除此單</button>' +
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
      .limit(120);

    if (res.error) {
      ordersListEl.innerHTML =
        '<div class="adm-alert adm-alert--error">讀取工單失敗，請點擊「重整」再試。</div>';
      return;
    }

    var fetched = res.data || [];
    var currentPendingIds = fetched
      .filter(function (o) {
        return o.status === "pending";
      })
      .map(function (o) {
        return o.id;
      });

    if (lastKnownPendingIds !== null) {
      var hasBrandNew = currentPendingIds.some(function (id) {
        return lastKnownPendingIds.indexOf(id) === -1;
      });
      if (hasBrandNew) playAlertChime();
    }
    lastKnownPendingIds = currentPendingIds;

    allOrders = fetched;
    await batchSignOrderMedia(allOrders);
    renderOrders();
  }

  // Realtime 即時監聽新單與師傅完工回傳
  sb.channel("admin-orders-live")
    .on(
      "postgres_changes",
      { event: "*", schema: "public", table: "service_orders" },
      function () {
        if (!appView.hidden) {
          loadOrders();
        }
      }
    )
    .subscribe();

  // 保養週期變更自動儲存
  if (ordersListEl) {
    ordersListEl.addEventListener("change", async function (e) {
      var cycleSel = e.target.closest("[data-cycle-for]");
      if (!cycleSel) return;
      var oid = cycleSel.getAttribute("data-cycle-for");
      var rawDays = cycleSel.value;
      var daysNum = rawDays ? Number(rawDays) : null;
      var nextDate = daysNum ? addDaysToToday(daysNum) : null;

      var up = await sb
        .from("service_orders")
        .update({
          maintenance_cycle_days: daysNum,
          next_followup_date: nextDate,
          updated_at: new Date().toISOString()
        })
        .eq("id", oid);

      if (!up.error) {
        var found = allOrders.find(function (x) {
          return x.id === oid;
        });
        if (found) {
          found.maintenance_cycle_days = daysNum;
          found.next_followup_date = nextDate;
        }
        updateBadgesAndFollowupBanner();
        renderFollowupTab();
        showOrdersFeedback(
          nextDate ? "已排定老客戶回訪提醒日：" + nextDate : "已取消此單定期回訪提醒"
        );
      }
    });

    ordersListEl.addEventListener("click", async function (e) {
      var zoomBox = e.target.closest("[data-zoom-src]");
      if (zoomBox) {
        openLightbox(zoomBox.getAttribute("data-zoom-src"));
        return;
      }

      // 單一主師傅一鍵派工（自動續期 14 天不過期連結並轉傳 LINE）
      var dpBtn = e.target.closest("[data-dispatch-master]");
      if (dpBtn) {
        var dpId = dpBtn.getAttribute("data-dispatch-master");
        var sOrder = allOrders.find(function (x) {
          return x.id === dpId;
        });
        if (!sOrder) return;

        var newExp = new Date(Date.now() + 14 * 86400 * 1000).toISOString();
        var nextStatus = sOrder.status === "pending" ? "scheduled" : sOrder.status;
        await sb
          .from("service_orders")
          .update({
            dispatch_expires_at: newExp,
            status: nextStatus,
            updated_at: new Date().toISOString()
          })
          .eq("id", dpId);
        sOrder.status = nextStatus;
        renderOrders();

        var dpUrl =
          CFG.baseUrl.replace(/\/$/, "") +
          "/dispatch/?t=" +
          encodeURIComponent(sOrder.dispatch_token);
        var lines = [
          "【嵹基師傅派工單】" + sOrder.location,
          "客戶電話：" + sOrder.contact_phone,
          "工項：" + (sOrder.service_types || []).join("、")
        ];
        var fast = [sOrder.access_height, sOrder.hose_distance, sOrder.water_source].filter(Boolean);
        if (fast.length) lines.push("現場條件：" + fast.join("｜"));
        if (Array.isArray(sOrder.symptoms) && sOrder.symptoms.length) {
          lines.push("徵兆：" + sOrder.symptoms.join("、"));
        }
        if (sOrder.admin_memo) lines.push("交代備註：" + sOrder.admin_memo);
        lines.push("👉 點開看紅圈照片／短片＆導航＆收工回報：");
        lines.push(dpUrl);
        var shareText = lines.join("\n");

        if (navigator.share) {
          navigator.share({ title: "嵹基派工單", text: shareText }).catch(function () {});
        } else {
          window.open(
            "https://line.me/R/share?text=" + encodeURIComponent(shareText),
            "_blank",
            "noopener"
          );
        }
        return;
      }

      // 一鍵核准師傅回傳的完工照上架至官網實績牆
      var appBtn = e.target.closest("[data-approve-portfolio]");
      if (appBtn) {
        var apId = appBtn.getAttribute("data-approve-portfolio");
        var ord = allOrders.find(function (x) {
          return x.id === apId;
        });
        if (!ord || !ord.worker_after_url) return;

        appBtn.disabled = true;
        appBtn.textContent = "正在同步至官網首頁與地區頁...";

        var areaInfo = matchAreaInfoFromOrder(ord);
        var primaryService = (ord.service_types && ord.service_types[0]) || "專業疏濬清淤";
        var autoTitle = areaInfo.label + "｜" + primaryService + "現場完工實錄";
        var autoSummary =
          ord.worker_report_note ||
          "主師傅攜重裝備到場施作，完工後大量放水實測排水順暢並復原周邊環境。";

        var ins = await sb.from("portfolio_cases").insert({
          work_date: new Date().toISOString().slice(0, 10),
          region: areaInfo.region,
          area_slug: areaInfo.slug,
          area_label: areaInfo.label,
          service_tag: primaryService,
          title: autoTitle,
          summary: autoSummary,
          before_image_url: ord.worker_before_url || "",
          after_image_url: ord.worker_after_url,
          is_published: true
        });

        if (!ins.error) {
          await sb
            .from("service_orders")
            .update({ portfolio_published: true, updated_at: new Date().toISOString() })
            .eq("id", apId);
          ord.portfolio_published = true;
          pingSearchEnginesForArea(areaInfo.slug);
          renderOrders();
          await loadPortfolioCases();
          showOrdersFeedback("已核准上架並自動通知搜尋引擎收錄！可至「＋發實績」一鍵複製 FB／Google 商家貼文。");
        } else {
          appBtn.disabled = false;
          appBtn.textContent = "一鍵核准上架官網實績";
          window.alert("上架失敗：" + ins.error.message);
        }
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
          showOrdersFeedback("已儲存報價金額與備註！");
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

  // 老客戶回訪雷達事件（複製客製問候訊息並開 LINE ／ 順延下一期）
  if (followupListEl) {
    followupListEl.addEventListener("click", async function (e) {
      var copyBtn = e.target.closest("[data-copy-followup]");
      if (copyBtn) {
        var fid = copyBtn.getAttribute("data-copy-followup");
        var ord = allOrders.find(function (x) {
          return x.id === fid;
        });
        if (!ord) return;

        var greetName = ord.contact_name || "您好";
        var svc = (ord.service_types || []).join("、") || "管線清疏保養";
        var msg =
          greetName +
          "您好，這裡是【嵹基環保清潔工程】，上次協助貴單位於「" +
          ord.location +
          "」施作「" +
          svc +
          "」已屆定期巡檢保養週期。近期主師傅有排定周邊路線，是否需順道為您安排抽洗保養，預防淤塞反水？歡迎直接回覆或撥專線 0978-771-779，謝謝您！";

        if (navigator.clipboard) {
          await navigator.clipboard.writeText(msg).catch(function () {});
        }
        var nowIso = new Date().toISOString();
        await sb.from("service_orders").update({ last_followup_at: nowIso }).eq("id", fid);
        ord.last_followup_at = nowIso;
        renderFollowupTab();

        if (followupFeedbackEl) {
          followupFeedbackEl.textContent = "已複製專屬回訪訊息！正在開啟 LINE 可直接貼上傳給客戶。";
          followupFeedbackEl.hidden = false;
        }
        window.open("https://line.me/R/share?text=" + encodeURIComponent(msg), "_blank", "noopener");
        return;
      }

      var bumpBtn = e.target.closest("[data-bump-followup]");
      if (bumpBtn) {
        var bid = bumpBtn.getAttribute("data-bump-followup");
        var bOrd = allOrders.find(function (x) {
          return x.id === bid;
        });
        if (!bOrd) return;
        var cyc = bOrd.maintenance_cycle_days || 90;
        var nextD = addDaysToToday(cyc);
        var nowIso2 = new Date().toISOString();
        await sb
          .from("service_orders")
          .update({ next_followup_date: nextD, last_followup_at: nowIso2 })
          .eq("id", bid);
        bOrd.next_followup_date = nextD;
        bOrd.last_followup_at = nowIso2;
        updateBadgesAndFollowupBanner();
        renderFollowupTab();
        if (followupFeedbackEl) {
          followupFeedbackEl.textContent = "已標記完成回訪，下次提醒日自動順延至 " + nextD + "！";
          followupFeedbackEl.hidden = false;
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
     5. 10 秒手動發工地實績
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
      var groups = {};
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
      caseDateEl.value = addDaysToToday(0);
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
          work_date: caseDateEl.value || addDaysToToday(0),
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

        showPubAlert("發布成功！官網首頁與「" + areaLabel + "」專頁已即時更新並自動推播搜尋引擎收錄！點下方「複製宣傳貼文」即可一鍵發 FB／Google 商家。", false);
        pingSearchEnginesForArea(areaSlug);
        await loadPortfolioCases();
      } catch (err) {
        showPubAlert("發布失敗：" + (err.message || "請檢查網路連線後重試"), true);
      } finally {
        pubSubmitBtn.disabled = false;
        pubSubmitBtn.textContent = "立即發布上官網（首頁＋地區頁同步）";
      }
    });
  }

  var allAdminCases = [];

  async function pingSearchEnginesForArea(areaSlug) {
    if (!CFG.dispatchApiUrl || !sb) return;
    try {
      var sess = await sb.auth.getSession();
      var tok = sess && sess.data && sess.data.session ? sess.data.session.access_token : "";
      if (!tok) return;
      await fetch(CFG.dispatchApiUrl, {
        method: "POST",
        headers: {
          apikey: CFG.supabasePublishableKey,
          "Content-Type": "application/json"
        },
        body: JSON.stringify({
          action: "ping_indexnow",
          access_token: tok,
          area_slug: areaSlug || ""
        })
      });
    } catch (_e) {}
  }

  function buildSocialPostFromCase(c) {
    var areaUrl =
      "https://www.xn--ruqq1ruueomay97dpzbl8pr7k.com/areas/" +
      (c.area_slug || "index") +
      ".html";
    return (
      "【" +
      (c.area_label || "現場") +
      "｜" +
      (c.service_tag || "重裝清淤") +
      " 完工實拍】\n" +
      (c.title || "") +
      "\n" +
      (c.summary ? c.summary + "\n" : "") +
      "\n" +
      "一般通管條鑽不過的水泥油塊、傳統抽肥車吸不上來的 18 米深池與污泥桶槽，交給嵹基主師傅重裝一次搞定（全台出車・統編 61536769 可開正式報帳憑證）。\n" +
      "📞 主師傅專線：0978-771-779\n" +
      "💬 加 LINE 傳照評估：https://lin.ee/78j4KvY\n" +
      "🔗 現場實拍對比：" +
      areaUrl +
      "\n" +
      "#嵹基環保清潔工程 #高壓水刀通管 #18米深抽污泥 #水泥堵管切除 #截油槽清洗 #桶槽清洗 #箱涵清淤"
    );
  }

  async function loadPortfolioCases() {
    if (!caseAdminListEl) return;
    var res = await sb
      .from("portfolio_cases")
      .select("*")
      .order("work_date", { ascending: false })
      .order("id", { ascending: false });

    if (res.error || !Array.isArray(res.data)) return;
    allAdminCases = res.data;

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
          '      <button type="button" class="mini-btn" style="background:#059669;color:#fff;border-color:#059669;" data-copy-social="' +
          c.id +
          '">複製FB/商家宣傳文</button>' +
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
      var socBtn = e.target.closest("[data-copy-social]");
      if (socBtn) {
        var scid = Number(socBtn.getAttribute("data-copy-social"));
        var foundCase = allAdminCases.find(function (x) {
          return Number(x.id) === scid;
        });
        if (foundCase) {
          var postTxt = buildSocialPostFromCase(foundCase);
          try {
            await navigator.clipboard.writeText(postTxt);
          } catch (_err) {
            var ta = document.createElement("textarea");
            ta.value = postTxt;
            document.body.appendChild(ta);
            ta.select();
            document.execCommand("copy");
            document.body.removeChild(ta);
          }
          var oldLabel = socBtn.textContent;
          socBtn.textContent = "✅ 已複製貼文！";
          setTimeout(function () {
            socBtn.textContent = oldLabel;
          }, 2200);
        }
        return;
      }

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
     6. 修改密碼與登出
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
