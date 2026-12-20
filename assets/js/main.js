/**
 * 嵹基環保清潔工程 — 官網核心互動與雲端串接腳本
 * 功能：
 * 1. 行動版導覽抽屜、Before/After 滑桿、核心 6 大工項互動頁籤、統編一鍵複製
 * 2. 動態載入 Supabase 真實工地實績牆（首頁縣市篩選 ＋ 18 地區頁自動對應餵養）
 * 3. 現場照片自動壓縮 ＋ 點擊開啟「手指畫紅圈／箭頭標註 (Photo Markup)」
 * 4. 現場 5～10 秒排水／反水短片驗證、即時預覽與直傳雲端儲存桶
 * 5. 零漏單雲端工單寫入（Supabase Postgres）＋ 自動背景寄送 Gmail 通知備援
 */
(function () {
  "use strict";

  var CFG = window.JIANGJI_CONFIG || {
    baseUrl: "https://www.xn--ruqq1ruueomay97dpzbl8pr7k.com",
    companyName: "嵹基環保清潔工程",
    taxId: "61536769",
    phoneRaw: "0978771779",
    phoneFormatted: "0978-771-779",
    supabaseUrl: "https://hvqtalqitgjpxikavmry.supabase.co",
    supabasePublishableKey: "sb_publishable_3YUhhsvBZ398YpKHGaJccA_1meTtDgH",
    orderMediaBucket: "order-media",
    portfolioMediaBucket: "portfolio-media",
    formSubmitAjaxUrl: "https://formsubmit.co/ajax/love1981700305@gmail.com",
    maxPhotos: 3,
    maxPhotoEdgePx: 1280,
    photoJpegQuality: 0.82,
    maxVideoBytes: 25 * 1024 * 1024,
    maxVideoDurationSec: 20,
    noticeStorageKey: "jiangji_notice_dismissed_v2"
  };

  function getRootPrefix() {
    if (document.body && document.body.dataset && document.body.dataset.rootPrefix) {
      return document.body.dataset.rootPrefix;
    }
    return /\/areas\//.test(window.location.pathname) ? "../" : "";
  }

  function resolveAssetUrl(rawUrl) {
    if (!rawUrl) return "";
    if (/^https?:\/\//i.test(rawUrl) || /^data:/i.test(rawUrl)) return rawUrl;
    var clean = rawUrl.replace(/^\.?\//, "");
    return getRootPrefix() + clean;
  }

  function escapeHtml(str) {
    return String(str || "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;")
      .replace(/'/g, "&#39;");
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
     1. 行動版選單抽屜
     ------------------------------------------------------------------------ */
  var menuBtn = document.getElementById("menu-toggle-btn");
  var mobileDrawer = document.getElementById("mobile-drawer");

  if (menuBtn && mobileDrawer) {
    menuBtn.addEventListener("click", function () {
      var isOpen = mobileDrawer.classList.toggle("is-open");
      menuBtn.setAttribute("aria-expanded", String(isOpen));
      menuBtn.textContent = isOpen ? "關閉" : "選單";
    });

    mobileDrawer.querySelectorAll("a").forEach(function (link) {
      link.addEventListener("click", function () {
        mobileDrawer.classList.remove("is-open");
        menuBtn.setAttribute("aria-expanded", "false");
        menuBtn.textContent = "選單";
      });
    });
  }

  /* ------------------------------------------------------------------------
     2. Before / After 施作前後拖曳對比滑桿
     ------------------------------------------------------------------------ */
  function bindBaSliders(root) {
    (root || document).querySelectorAll(".ba-slider").forEach(function (slider) {
      var range = slider.querySelector(".ba-slider__range");
      if (!range || slider.dataset.bound === "1") return;
      slider.dataset.bound = "1";

      function updatePosition(val) {
        var clamped = Math.max(0, Math.min(100, Number(val)));
        slider.style.setProperty("--pos", clamped + "%");
      }

      updatePosition(range.value);
      range.addEventListener("input", function () {
        updatePosition(range.value);
      });
    });
  }
  bindBaSliders(document);

  /* ------------------------------------------------------------------------
     3. 核心服務 6 大工項互動頁籤 (Tabs) 與工項預選聯動
     ------------------------------------------------------------------------ */
  var tabButtons = Array.from(document.querySelectorAll('.service-tab-btn[role="tab"]'));
  var tabPanels = Array.from(document.querySelectorAll('.service-panel[role="tabpanel"]'));

  function activateServiceTab(targetTabId) {
    if (!tabButtons.length) return;
    tabButtons.forEach(function (btn) {
      var isMatch = btn.id === targetTabId;
      btn.setAttribute("aria-selected", String(isMatch));
      btn.tabIndex = isMatch ? 0 : -1;
    });
    tabPanels.forEach(function (panel) {
      var ownerId = panel.getAttribute("aria-labelledby");
      panel.hidden = ownerId !== targetTabId;
    });
  }

  if (tabButtons.length && tabPanels.length) {
    tabButtons.forEach(function (btn, idx) {
      btn.addEventListener("click", function () {
        activateServiceTab(btn.id);
      });
      btn.addEventListener("keydown", function (event) {
        var nextIdx = null;
        if (event.key === "ArrowRight") nextIdx = (idx + 1) % tabButtons.length;
        if (event.key === "ArrowLeft") nextIdx = (idx - 1 + tabButtons.length) % tabButtons.length;
        if (nextIdx !== null) {
          event.preventDefault();
          var nextBtn = tabButtons[nextIdx];
          activateServiceTab(nextBtn.id);
          nextBtn.focus();
        }
      });
    });

    document.querySelectorAll("[data-jump-tab]").forEach(function (link) {
      link.addEventListener("click", function () {
        var targetTab = link.getAttribute("data-jump-tab");
        if (targetTab) activateServiceTab(targetTab);
      });
    });
  }

  document.querySelectorAll("[data-preset-service]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var serviceVal = btn.getAttribute("data-preset-service");
      if (!serviceVal) return;
      var checkbox = document.querySelector(
        '#service-check-group input[type="checkbox"][value="' + serviceVal + '"]'
      );
      if (checkbox) {
        checkbox.checked = true;
        checkbox.dispatchEvent(new Event("change", { bubbles: true }));
      }
    });
  });

  // 地區快速填入按鈕
  document.querySelectorAll("[data-quick-region]").forEach(function (chip) {
    chip.addEventListener("click", function () {
      var locInput = document.getElementById("location");
      if (!locInput) return;
      var regionVal = chip.getAttribute("data-quick-region") || "";
      if (!locInput.value.trim() || /^(嘉義|台南|高雄)$/.test(locInput.value.trim())) {
        locInput.value = regionVal;
      } else if (locInput.value.indexOf(regionVal) === -1) {
        locInput.value = regionVal + " " + locInput.value.trim();
      }
      locInput.focus();
    });
  });

  /* ------------------------------------------------------------------------
     4. 剪貼簿複製（統一編號一鍵複製）
     ------------------------------------------------------------------------ */
  function copyTextToClipboard(text) {
    if (navigator.clipboard && window.isSecureContext) {
      return navigator.clipboard.writeText(text);
    }
    return new Promise(function (resolve, reject) {
      var textarea = document.createElement("textarea");
      textarea.value = text;
      textarea.setAttribute("readonly", "");
      textarea.style.position = "fixed";
      textarea.style.left = "-9999px";
      document.body.appendChild(textarea);
      textarea.select();
      try {
        var ok = document.execCommand("copy");
        document.body.removeChild(textarea);
        if (ok) resolve();
        else reject(new Error("copy failed"));
      } catch (err) {
        document.body.removeChild(textarea);
        reject(err);
      }
    });
  }

  document.querySelectorAll("[data-copy-target]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var targetId = btn.getAttribute("data-copy-target");
      var targetEl = document.getElementById(targetId);
      if (!targetEl) return;
      var originalLabel = btn.textContent;
      copyTextToClipboard(targetEl.textContent.trim())
        .then(function () {
          btn.classList.add("is-copied");
          btn.textContent = "已複製";
          setTimeout(function () {
            btn.classList.remove("is-copied");
            btn.textContent = originalLabel;
          }, 2000);
        })
        .catch(function () {
          btn.textContent = "請手動複製";
        });
    });
  });

  /* ------------------------------------------------------------------------
     5. 雲端真實工地實績動態載入（首頁 #live-portfolio-grid 與 18 地區頁 #area-live-portfolio）
     ------------------------------------------------------------------------ */
  var homePortfolioGrid = document.getElementById("live-portfolio-grid");
  var areaPortfolioGrid = document.getElementById("area-live-portfolio");
  var allPortfolioCases = [];
  var activeRegionFilter = "all";

  function buildPortfolioCardHtml(item) {
    var afterUrl = escapeHtml(resolveAssetUrl(item.after_image_url));
    var beforeUrl = item.before_image_url
      ? escapeHtml(resolveAssetUrl(item.before_image_url))
      : "";
    var dateStr = escapeHtml(item.work_date || "");
    var areaLabel = escapeHtml(item.area_label || item.region || "");
    var serviceTag = escapeHtml(item.service_tag || "現場實績");
    var title = escapeHtml(item.title || "");
    var summary = escapeHtml(item.summary || "");

    var mediaHtml = "";
    if (beforeUrl) {
      mediaHtml =
        '<div class="ba-slider live-case-card__media">' +
        '  <img class="ba-slider__img ba-slider__img--after" src="' +
        afterUrl +
        '" alt="施作後：' +
        title +
        '" loading="lazy" />' +
        '  <img class="ba-slider__img ba-slider__img--before" src="' +
        beforeUrl +
        '" alt="施作前：' +
        title +
        '" loading="lazy" />' +
        '  <span class="ba-slider__label ba-slider__label--before">施作前</span>' +
        '  <span class="ba-slider__label ba-slider__label--after">完工後</span>' +
        '  <div class="ba-slider__divider" aria-hidden="true"></div>' +
        '  <div class="ba-slider__handle" aria-hidden="true">⇄</div>' +
        '  <input class="ba-slider__range" type="range" min="0" max="100" value="48" aria-label="左右拖曳檢視施作前後對比" />' +
        "</div>";
    } else {
      mediaHtml =
        '<div class="live-case-card__media">' +
        '  <img class="live-case-card__img" src="' +
        afterUrl +
        '" alt="' +
        title +
        '" loading="lazy" />' +
        '  <span class="live-case-card__corner-badge">現場實拍紀錄</span>' +
        "</div>";
    }

    return (
      '<article class="live-case-card">' +
      mediaHtml +
      '  <div class="live-case-card__body">' +
      '    <div class="live-case-card__meta">' +
      '      <span class="live-case-card__area">' +
      areaLabel +
      "</span>" +
      '      <span class="live-case-card__tag">' +
      serviceTag +
      "</span>" +
      (dateStr ? '<time class="live-case-card__date mono">' + dateStr + "</time>" : "") +
      "    </div>" +
      '    <h3 class="live-case-card__title">' +
      title +
      "</h3>" +
      (summary ? '<p class="live-case-card__desc">' + summary + "</p>" : "") +
      "  </div>" +
      "</article>"
    );
  }

  function renderHomePortfolio() {
    if (!homePortfolioGrid) return;
    var filtered =
      activeRegionFilter === "all"
        ? allPortfolioCases
        : allPortfolioCases.filter(function (c) {
            if (activeRegionFilter === "高雄") {
              return c.region === "高雄" || c.region === "屏東・東部";
            }
            return c.region === activeRegionFilter;
          });

    if (!filtered.length) {
      homePortfolioGrid.innerHTML =
        '<p class="live-portfolio-empty">本區近期專案實績整理上傳中（全台各縣市皆可調度出車），歡迎瀏覽全部完工紀錄或直接傳照洽詢。</p>';
      return;
    }

    homePortfolioGrid.innerHTML = filtered.slice(0, 9).map(buildPortfolioCardHtml).join("");
    bindBaSliders(homePortfolioGrid);
  }

  function renderAreaPortfolio() {
    if (!areaPortfolioGrid) return;
    var targetSlug = areaPortfolioGrid.getAttribute("data-area-slug") || "";
    var targetRegion = areaPortfolioGrid.getAttribute("data-area-region") || "";
    var subtitleEl = document.getElementById("area-live-portfolio-note");

    // 優先置頂「師傅／後台真實新上傳」且屬於本區的照片；預設種子圖則嚴格保持 work_date 排序（確保水泥管永遠排最後）
    var realExact = allPortfolioCases.filter(function (c) {
      return c.area_slug === targetSlug && /^https?:\/\//i.test(c.after_image_url || "");
    });
    var restOrdered = allPortfolioCases.filter(function (c) {
      return realExact.indexOf(c) === -1;
    });

    var combined = realExact.concat(restOrdered).slice(0, 5);
    if (!combined.length) {
      combined = allPortfolioCases.slice(0, 3);
    }

    if (!combined.length) {
      areaPortfolioGrid.hidden = true;
      return;
    }

    if (subtitleEl) {
      subtitleEl.textContent = realExact.length
        ? "由工程車現場完工直接拍照上傳之本區與鄰近工地實績"
        : "由工程車現場完工直接拍照上傳之" + (targetRegion || "全台") + "近期工地實績";
    }

    areaPortfolioGrid.innerHTML = combined.map(buildPortfolioCardHtml).join("");
    bindBaSliders(areaPortfolioGrid);
  }

  async function loadCloudPortfolio() {
    if (!homePortfolioGrid && !areaPortfolioGrid) return;
    if (!CFG.supabaseUrl || !CFG.supabasePublishableKey) return;

    try {
      var endpoint =
        CFG.supabaseUrl +
        "/rest/v1/portfolio_cases?is_published=eq.true&select=id,work_date,region,area_slug,area_label,service_tag,title,summary,before_image_url,after_image_url&order=work_date.desc,id.desc&limit=18";
      var res = await fetch(endpoint, {
        headers: {
          apikey: CFG.supabasePublishableKey,
          Accept: "application/json"
        }
      });
      if (!res.ok) return;
      var rows = await res.json();
      if (Array.isArray(rows) && rows.length) {
        allPortfolioCases = rows;
        renderHomePortfolio();
        renderAreaPortfolio();
      }
    } catch (_err) {
      // 網路離線時保留靜態 Before/After 對比區塊，不影響頁面瀏覽
    }
  }

  document.querySelectorAll("[data-portfolio-filter]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      activeRegionFilter = btn.getAttribute("data-portfolio-filter") || "all";
      document.querySelectorAll("[data-portfolio-filter]").forEach(function (b) {
        var active = b === btn;
        b.classList.toggle("is-active", active);
        b.setAttribute("aria-pressed", String(active));
      });
      renderHomePortfolio();
    });
  });

  loadCloudPortfolio();

  /* ------------------------------------------------------------------------
     6. 現場照片上傳 ＋ 手指畫紅圈／箭頭標註 (Photo Markup)
     ------------------------------------------------------------------------ */
  var photoDropzone = document.getElementById("photo-dropzone");
  var photoInput = document.getElementById("site-photos");
  var photoPreviewList = document.getElementById("photo-preview-list");
  var photoStatus = document.getElementById("photo-upload-status");
  var selectedPhotos = [];

  function setPhotoStatus(msg) {
    if (!photoStatus) return;
    if (!msg) {
      photoStatus.textContent = "";
      photoStatus.hidden = true;
    } else {
      photoStatus.textContent = msg;
      photoStatus.hidden = false;
    }
  }

  function compressImageFile(file, indexLabel) {
    return new Promise(function (resolve, reject) {
      var reader = new FileReader();
      reader.onerror = function () {
        reject(new Error("讀取照片失敗"));
      };
      reader.onload = function (ev) {
        var img = new Image();
        img.onerror = function () {
          reject(new Error("不支援的圖片格式，請改選 JPG / PNG / WebP"));
        };
        img.onload = function () {
          var w = img.naturalWidth || img.width;
          var h = img.naturalHeight || img.height;
          var maxEdge = CFG.maxPhotoEdgePx;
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

          var dataUrl = canvas.toDataURL("image/jpeg", CFG.photoJpegQuality);
          canvas.toBlob(
            function (blob) {
              if (!blob) {
                reject(new Error("圖片壓縮失敗"));
                return;
              }
              var safeName = "site_photo_" + indexLabel + ".jpg";
              resolve({
                name: safeName,
                mimeType: "image/jpeg",
                sizeKb: Math.max(1, Math.round(blob.size / 1024)),
                originalDataUrl: dataUrl,
                dataUrl: dataUrl,
                file: new File([blob], safeName, { type: "image/jpeg" }),
                hasMarkup: false,
                markupActions: [],
                markupTag: ""
              });
            },
            "image/jpeg",
            CFG.photoJpegQuality
          );
        };
        img.src = ev.target.result;
      };
      reader.readAsDataURL(file);
    });
  }

  function openMarkupForPhoto(idx) {
    var item = selectedPhotos[idx];
    if (!item || !window.JiangjiPhotoMarkup) return;

    window.JiangjiPhotoMarkup.open(item, function (res) {
      var safeName = "site_photo_marked_" + (idx + 1) + ".jpg";
      item.dataUrl = res.dataUrl;
      item.sizeKb = res.sizeKb;
      item.file = new File([res.blob], safeName, { type: "image/jpeg" });
      item.hasMarkup = Boolean(res.hasMarkup);
      item.markupActions = res.markupActions || [];
      item.markupTag = res.markupTag || "";

      // 若標註了管徑比例標籤，自動同步表單內的管徑欄位
      var pipeSelect = document.getElementById("pipe-size-ref");
      if (pipeSelect && res.markupTag && !pipeSelect.value) {
        if (res.markupTag.indexOf("2-3吋") !== -1) {
          pipeSelect.value = "約寶特瓶粗（2–3 吋支管）";
        } else if (res.markupTag.indexOf("4-6吋") !== -1) {
          pipeSelect.value = "約碗公大（4–6 吋幹管）";
        }
      }
      renderPhotoPreviews();
    });
  }

  function renderPhotoPreviews() {
    if (!photoPreviewList) return;
    photoPreviewList.innerHTML = "";

    if (!selectedPhotos.length) {
      photoPreviewList.hidden = true;
      setPhotoStatus("");
      return;
    }

    photoPreviewList.hidden = false;
    selectedPhotos.forEach(function (item, idx) {
      var wrap = document.createElement("div");
      wrap.className = "photo-thumb" + (item.hasMarkup ? " photo-thumb--marked" : "");

      var img = document.createElement("img");
      img.src = item.dataUrl;
      img.alt = "現場照片預覽 " + (idx + 1);
      img.title = "點擊開啟手指畫圈標註";
      img.addEventListener("click", function () {
        openMarkupForPhoto(idx);
      });

      var markupBtn = document.createElement("button");
      markupBtn.type = "button";
      markupBtn.className = "photo-thumb__markup-btn";
      markupBtn.textContent = item.hasMarkup ? "✓ 已標註" : "✎ 畫圈標註";
      markupBtn.addEventListener("click", function (e) {
        e.preventDefault();
        e.stopPropagation();
        openMarkupForPhoto(idx);
      });

      var rmBtn = document.createElement("button");
      rmBtn.type = "button";
      rmBtn.className = "photo-thumb__remove";
      rmBtn.textContent = "×";
      rmBtn.setAttribute("aria-label", "移除第 " + (idx + 1) + " 張照片");
      rmBtn.addEventListener("click", function (e) {
        e.preventDefault();
        e.stopPropagation();
        selectedPhotos.splice(idx, 1);
        renderPhotoPreviews();
      });

      wrap.appendChild(img);
      wrap.appendChild(markupBtn);
      wrap.appendChild(rmBtn);
      photoPreviewList.appendChild(wrap);
    });

    var markedCount = selectedPhotos.filter(function (p) {
      return p.hasMarkup;
    }).length;
    var tip = markedCount
      ? "（已完成 " + markedCount + " 張紅圈標註）"
      : "— 點擊縮圖「畫圈標註」可用手指圈出堵塞點";
    setPhotoStatus("已選 " + selectedPhotos.length + "/" + CFG.maxPhotos + " 張現場照片 " + tip);
  }

  async function handleIncomingPhotos(fileList) {
    if (!fileList || !fileList.length) return;
    var remaining = CFG.maxPhotos - selectedPhotos.length;
    if (remaining <= 0) {
      setPhotoStatus("最多上傳 " + CFG.maxPhotos + " 張照片，請先刪除舊照片再重選。");
      return;
    }

    var incoming = Array.from(fileList)
      .filter(function (f) {
        return f && f.type && f.type.indexOf("image/") === 0;
      })
      .slice(0, remaining);

    if (!incoming.length) {
      setPhotoStatus("請選擇圖片檔案（JPG / PNG / WebP）。");
      return;
    }

    setPhotoStatus("正在最佳化壓縮照片...");
    for (var i = 0; i < incoming.length; i++) {
      try {
        var compressed = await compressImageFile(incoming[i], String(selectedPhotos.length + 1));
        selectedPhotos.push(compressed);
      } catch (err) {
        setPhotoStatus(err.message || "部分照片無法讀取，請改選 JPG 或 PNG。");
      }
    }
    renderPhotoPreviews();
  }

  if (photoInput) {
    photoInput.addEventListener("change", function () {
      handleIncomingPhotos(photoInput.files);
      photoInput.value = "";
    });
  }

  if (photoDropzone) {
    ["dragenter", "dragover"].forEach(function (evName) {
      photoDropzone.addEventListener(evName, function (e) {
        e.preventDefault();
        photoDropzone.classList.add("is-dragover");
      });
    });
    ["dragleave", "drop"].forEach(function (evName) {
      photoDropzone.addEventListener(evName, function (e) {
        e.preventDefault();
        photoDropzone.classList.remove("is-dragover");
      });
    });
    photoDropzone.addEventListener("drop", function (e) {
      if (e.dataTransfer && e.dataTransfer.files) {
        handleIncomingPhotos(e.dataTransfer.files);
      }
    });
  }

  /* ------------------------------------------------------------------------
     7. 現場 5～10 秒排水／反水短片上傳與即時預覽
     ------------------------------------------------------------------------ */
  var videoInput = document.getElementById("site-video");
  var videoPreviewBox = document.getElementById("video-preview-box");
  var videoStatus = document.getElementById("video-upload-status");
  var selectedVideo = null; // { file, objectUrl, durationSec, sizeMb, ext }

  function setVideoStatus(msg, isError) {
    if (!videoStatus) return;
    if (!msg) {
      videoStatus.textContent = "";
      videoStatus.hidden = true;
      videoStatus.classList.remove("is-error");
    } else {
      videoStatus.textContent = msg;
      videoStatus.hidden = false;
      videoStatus.classList.toggle("is-error", Boolean(isError));
    }
  }

  function clearSelectedVideo() {
    if (selectedVideo && selectedVideo.objectUrl) {
      try {
        URL.revokeObjectURL(selectedVideo.objectUrl);
      } catch (_e) {}
    }
    selectedVideo = null;
    if (videoPreviewBox) {
      videoPreviewBox.innerHTML = "";
      videoPreviewBox.hidden = true;
    }
    setVideoStatus("", false);
  }

  function probeVideoDuration(objectUrl) {
    return new Promise(function (resolve) {
      var probe = document.createElement("video");
      var settled = false;
      probe.preload = "metadata";
      probe.muted = true;
      probe.playsInline = true;

      var timer = setTimeout(function () {
        if (!settled) {
          settled = true;
          resolve(null);
        }
      }, 3500);

      probe.onloadedmetadata = function () {
        if (settled) return;
        settled = true;
        clearTimeout(timer);
        var d = probe.duration;
        resolve(Number.isFinite(d) && d > 0 ? Math.round(d * 10) / 10 : null);
      };

      probe.onerror = function () {
        if (settled) return;
        settled = true;
        clearTimeout(timer);
        resolve(null);
      };

      probe.src = objectUrl;
    });
  }

  async function handleIncomingVideo(file) {
    if (!file) return;
    clearSelectedVideo();

    if (!file.type || file.type.indexOf("video/") !== 0) {
      setVideoStatus("請選擇手機錄影短片（MP4 / MOV / WebM）。", true);
      return;
    }

    if (file.size > CFG.maxVideoBytes) {
      var overMb = (file.size / (1024 * 1024)).toFixed(1);
      setVideoStatus(
        "短片檔案過大（" + overMb + " MB），單檔上限為 50 MB，建議截取 5～15 秒重點反水／堵塞畫面。",
        true
      );
      return;
    }

    var objUrl = URL.createObjectURL(file);
    var durationSec = await probeVideoDuration(objUrl);

    if (durationSec !== null && durationSec > CFG.maxVideoDurationSec) {
      URL.revokeObjectURL(objUrl);
      setVideoStatus(
        "此段影片長達 " +
          durationSec +
          " 秒，請截取 5～25 秒內的反水／堵塞重點畫面，上傳更快速。",
        true
      );
      return;
    }

    var extMatch = (file.name || "").match(/\.(mp4|mov|webm|3gp|m4v)$/i);
    var ext = extMatch ? extMatch[1].toLowerCase() : "mp4";
    if (ext === "m4v") ext = "mp4";

    var sizeMb = Math.max(0.1, Math.round((file.size / (1024 * 1024)) * 10) / 10);
    selectedVideo = {
      file: file,
      objectUrl: objUrl,
      durationSec: durationSec,
      sizeMb: sizeMb,
      ext: ext
    };

    if (videoPreviewBox) {
      var durText = durationSec ? durationSec + " 秒 · " : "";
      videoPreviewBox.innerHTML =
        '<div class="video-preview-card">' +
        '  <video class="video-preview-card__player" src="' +
        objUrl +
        '" controls playsinline preload="metadata"></video>' +
        '  <div class="video-preview-card__bar">' +
        '    <span class="mono">現場短片（' +
        durText +
        sizeMb +
        " MB）</span>" +
        '    <button type="button" class="video-preview-card__remove" id="remove-video-btn">移除短片</button>' +
        "  </div>" +
        "</div>";
      videoPreviewBox.hidden = false;

      var rmVidBtn = document.getElementById("remove-video-btn");
      if (rmVidBtn) {
        rmVidBtn.addEventListener("click", clearSelectedVideo);
      }
    }
    setVideoStatus("現場排水／反水短片已就緒，送出時將直傳工程後台。", false);
  }

  if (videoInput) {
    videoInput.addEventListener("change", function () {
      if (videoInput.files && videoInput.files[0]) {
        handleIncomingVideo(videoInput.files[0]);
      }
      videoInput.value = "";
    });
  }

  /* ------------------------------------------------------------------------
     8. 零漏單雲端工單儲存（Supabase Storage + Postgres）＋ 自動 Gmail 通知
     ------------------------------------------------------------------------ */
  var quoteForm = document.getElementById("quote-form");
  var submitBtn = document.getElementById("quote-submit-btn");
  var errorBox = document.getElementById("form-error-box");
  var errorMsg = document.getElementById("form-error-msg");
  var resultPanel = document.getElementById("form-result");
  var resultTitle = document.getElementById("form-result-title");
  var resultDesc = document.getElementById("form-result-desc");

  function showFormError(message) {
    if (!errorBox || !errorMsg) return;
    errorMsg.textContent = message;
    errorBox.hidden = false;
  }

  function clearFormError() {
    if (!errorBox || !errorMsg) return;
    errorMsg.textContent = "";
    errorBox.hidden = true;
  }

  function buildMonthFolder() {
    var now = new Date();
    return now.getFullYear() + "-" + String(now.getMonth() + 1).padStart(2, "0");
  }

  function buildTimestamp() {
    var now = new Date();
    return (
      now.getFullYear() +
      "/" +
      String(now.getMonth() + 1).padStart(2, "0") +
      "/" +
      String(now.getDate()).padStart(2, "0") +
      " " +
      String(now.getHours()).padStart(2, "0") +
      ":" +
      String(now.getMinutes()).padStart(2, "0")
    );
  }

  var progressBox = document.getElementById("upload-progress-box");
  var progressLabel = document.getElementById("upload-progress-label");
  var progressPct = document.getElementById("upload-progress-pct");
  var progressBar = document.getElementById("upload-progress-bar");

  function setUploadProgress(visible, labelText, pctNum) {
    if (!progressBox) return;
    progressBox.hidden = !visible;
    if (!visible) return;
    var clamped = Math.max(0, Math.min(100, Math.round(pctNum || 0)));
    if (progressLabel && labelText) progressLabel.textContent = labelText;
    if (progressPct) progressPct.textContent = clamped + "%";
    if (progressBar) progressBar.style.width = clamped + "%";
  }

  function xhrUploadOnce(url, fileObj, contentType, onByteProgress) {
    return new Promise(function (resolve, reject) {
      var xhr = new XMLHttpRequest();
      xhr.open("POST", url, true);
      xhr.setRequestHeader("apikey", CFG.supabasePublishableKey);
      xhr.setRequestHeader("Content-Type", contentType || fileObj.type || "application/octet-stream");
      xhr.setRequestHeader("x-upsert", "true");
      xhr.timeout = 120000;

      xhr.upload.onprogress = function (ev) {
        if (ev.lengthComputable && onByteProgress) {
          onByteProgress(ev.loaded, ev.total);
        }
      };

      xhr.onload = function () {
        if (xhr.status >= 200 && xhr.status < 300) {
          resolve();
        } else {
          var err = new Error("媒體上傳失敗 (" + xhr.status + ")");
          err.status = xhr.status;
          reject(err);
        }
      };

      xhr.onerror = function () {
        reject(new Error("網路訊號不穩連線中斷"));
      };

      xhr.ontimeout = function () {
        reject(new Error("上傳逾時"));
      };

      xhr.send(fileObj);
    });
  }

  async function uploadToOrderBucket(objectPath, fileObj, contentType, onFilePct, onRetryNotice) {
    var url =
      CFG.supabaseUrl +
      "/storage/v1/object/" +
      CFG.orderMediaBucket +
      "/" +
      objectPath;

    var maxAttempts = 3;
    for (var attempt = 1; attempt <= maxAttempts; attempt++) {
      try {
        await xhrUploadOnce(url, fileObj, contentType, function (loaded, total) {
          if (onFilePct && total > 0) {
            onFilePct(loaded / total);
          }
        });
        return objectPath;
      } catch (err) {
        // 4xx 檔案權限或大小錯誤不重試；網路斷線或 5xx 自動退避重試
        if (err && err.status && err.status >= 400 && err.status < 500 && err.status !== 408 && err.status !== 429) {
          throw err;
        }
        if (attempt === maxAttempts) {
          throw err;
        }
        if (onRetryNotice) {
          onRetryNotice(attempt + 1, maxAttempts);
        }
        await new Promise(function (r) {
          setTimeout(r, 1200 * attempt);
        });
      }
    }
    return objectPath;
  }

  async function triggerLockscreenWebPush(orderId) {
    if (!CFG.dispatchApiUrl || !orderId) return;
    await fetch(CFG.dispatchApiUrl, {
      method: "POST",
      headers: {
        apikey: CFG.supabasePublishableKey,
        "Content-Type": "application/json"
      },
      body: JSON.stringify({ action: "notify_new_order", order_id: orderId })
    });
  }

  async function saveOrderToSupabase(payload, onProgress) {
    var orderId = generateUuid();
    var monthDir = buildMonthFolder();
    var photoPaths = [];
    var hasMarkup = false;
    var videoPath = "";
    var videoDurationSec = null;

    var totalBytes =
      payload.photos.reduce(function (acc, p) {
        return acc + (p.file ? p.file.size : 0);
      }, 0) + (payload.video && payload.video.file ? payload.video.file.size : 0);
    var completedBytes = 0;

    function reportOverall(stageLabel, currentFileBytes, fraction) {
      if (totalBytes <= 0) {
        onProgress(stageLabel, 40);
        return;
      }
      var pct = Math.min(92, Math.round(((completedBytes + currentFileBytes * fraction) / totalBytes) * 90));
      onProgress(stageLabel, Math.max(4, pct));
    }

    if (payload.photos.length) {
      for (var i = 0; i < payload.photos.length; i++) {
        var p = payload.photos[i];
        if (p.hasMarkup) hasMarkup = true;
        var pSize = p.file ? p.file.size : 1;
        var pLabel = "正在上傳現場照片 (" + (i + 1) + "/" + payload.photos.length + ")...";
        reportOverall(pLabel, pSize, 0);
        var pPath = "orders/" + monthDir + "/" + orderId + "_photo_" + (i + 1) + ".jpg";
        await uploadToOrderBucket(
          pPath,
          p.file,
          "image/jpeg",
          function (frac) {
            reportOverall(pLabel, pSize, frac);
          },
          function (retryN, maxN) {
            onProgress("訊號微弱，自動重試上傳照片 (" + retryN + "/" + maxN + ")...", null);
          }
        );
        completedBytes += pSize;
        photoPaths.push(pPath);
      }
    }

    if (payload.video) {
      var vFile = payload.video.file;
      var vSize = vFile.size || 1;
      var vLabel = "正在上傳現場排水短片（" + payload.video.sizeMb + " MB）...";
      reportOverall(vLabel, vSize, 0);
      var vPath =
        "orders/" + monthDir + "/" + orderId + "_video." + (payload.video.ext || "mp4");
      var safeVideoMime = vFile.type || "video/mp4";
      if (safeVideoMime === "video/x-m4v") safeVideoMime = "video/mp4";
      await uploadToOrderBucket(
        vPath,
        vFile,
        safeVideoMime,
        function (frac) {
          reportOverall(vLabel, vSize, frac);
        },
        function (retryN, maxN) {
          onProgress("工地訊號微弱，正在自動重試短片續傳 (" + retryN + "/" + maxN + ")...", null);
        }
      );
      completedBytes += vSize;
      videoPath = vPath;
      videoDurationSec = payload.video.durationSec;
    }

    onProgress("正在寫入零漏單雲端派工系統...", 95);
    var row = {
      id: orderId,
      contact_phone: payload.contactPhone,
      contact_name: payload.contactName || "",
      contact_email: payload.contactEmail || "",
      company_tax_id: payload.companyTaxId || "",
      is_b2b: Boolean(payload.companyTaxId),
      area_slug: payload.areaSlug || "",
      location: payload.location,
      site_type: payload.siteType || "",
      service_types: payload.serviceTypes,
      symptoms: payload.symptoms || [],
      access_height: payload.accessHeight || "",
      hose_distance: payload.hoseDistance || "",
      water_source: payload.waterSource || "",
      pipe_size_ref: payload.pipeSizeRef || "",
      site_notes: payload.siteNotes || "",
      photo_paths: photoPaths,
      has_markup: hasMarkup,
      video_path: videoPath,
      video_duration_sec: videoDurationSec,
      source_page: window.location.pathname
    };

    var res = await fetch(CFG.supabaseUrl + "/rest/v1/service_orders", {
      method: "POST",
      headers: {
        apikey: CFG.supabasePublishableKey,
        "Content-Type": "application/json",
        Prefer: "return=minimal"
      },
      body: JSON.stringify(row)
    });

    if (!res.ok) {
      var dbErr = await res.text().catch(function () {
        return "";
      });
      throw new Error("寫入工單失敗 (" + res.status + ") " + dbErr);
    }

    onProgress("已完成建檔，正在發送鎖屏推播通知...", 100);
    triggerLockscreenWebPush(orderId).catch(function () {});

    return {
      orderId: orderId,
      photoCount: photoPaths.length,
      hasMarkup: hasMarkup,
      hasVideo: Boolean(videoPath)
    };
  }

  async function fireBackgroundEmailNotification(payload, timestamp) {
    if (!CFG.formSubmitAjaxUrl) return false;
    var isHttp =
      window.location.protocol === "http:" || window.location.protocol === "https:";
    if (!isHttp) return false;

    var badges = [];
    if (payload.photos.length) badges.push("附" + payload.photos.length + "張照");
    if (payload.video) badges.push("附現場短片");
    var badgeStr = badges.length ? " [" + badges.join("＋") + "]" : "";

    var subject =
      "【嵹基現勘工單】" +
      payload.location +
      "｜" +
      payload.serviceTypes.join("、") +
      "（" +
      payload.contactPhone +
      "）" +
      badgeStr;

    var formData = new FormData();
    formData.append("_subject", subject);
    formData.append("_template", "table");
    formData.append("_captcha", "false");
    formData.append("_honey", payload.honey || "");
    if (payload.contactEmail) formData.append("_replyto", payload.contactEmail);

    formData.append("送出時間", timestamp);
    formData.append("聯絡電話", payload.contactPhone);
    formData.append("施作地區", payload.location);
    formData.append("需求工項", payload.serviceTypes.join("、"));
    formData.append("現場堵塞徵兆", (payload.symptoms || []).join("、") || "未勾選");
    formData.append(
      "出車配裝快篩",
      [payload.accessHeight, payload.hoseDistance, payload.waterSource].filter(Boolean).join(" ｜ ") || "未指定"
    );
    formData.append("管徑／深槽比例", payload.pipeSizeRef || "未指定");
    formData.append("聯絡人／單位", payload.contactName || "未填（極速報修）");
    formData.append("報帳統編", payload.companyTaxId || "無");
    formData.append("施作場域", payload.siteType || "未指定");
    formData.append("現場狀況補充", payload.siteNotes || "無");
    formData.append(
      "手機接單後台檢視（含標註照與短片）",
      CFG.baseUrl.replace(/\/$/, "") + "/admin/"
    );

    payload.photos.forEach(function (p, idx) {
      formData.append("attachment_" + (idx + 1), p.file, "現場照片_" + (idx + 1) + ".jpg");
    });

    var resp = await fetch(CFG.formSubmitAjaxUrl, {
      method: "POST",
      headers: { Accept: "application/json" },
      body: formData
    });
    return resp.ok;
  }

  if (quoteForm) {
    quoteForm.addEventListener("submit", async function (event) {
      event.preventDefault();
      clearFormError();
      if (resultPanel) resultPanel.hidden = true;

      var honeyEl = document.getElementById("form-honey");
      var honey = honeyEl ? honeyEl.value.trim() : "";
      if (honey) return;

      var phoneEl = document.getElementById("contact-phone");
      var locEl = document.getElementById("location");
      var nameEl = document.getElementById("contact-name");
      var emailEl = document.getElementById("contact-email");
      var taxIdEl = document.getElementById("company-tax-id");
      var siteTypeEl = document.getElementById("site-type");
      var pipeRefEl = document.getElementById("pipe-size-ref");
      var accessHeightEl = document.getElementById("access-height");
      var hoseDistEl = document.getElementById("hose-distance");
      var waterSrcEl = document.getElementById("water-source");
      var notesEl = document.getElementById("site-notes");
      var consentEl = document.getElementById("privacy-consent");

      var contactPhone = phoneEl ? phoneEl.value.trim() : "";
      var location = locEl ? locEl.value.trim() : "";
      var contactName = nameEl ? nameEl.value.trim() : "";
      var contactEmail = emailEl ? emailEl.value.trim() : "";
      var companyTaxId = taxIdEl ? taxIdEl.value.trim() : "";
      var siteType = siteTypeEl ? siteTypeEl.value.trim() : "";
      var pipeSizeRef = pipeRefEl ? pipeRefEl.value.trim() : "";
      var accessHeight = accessHeightEl ? accessHeightEl.value.trim() : "";
      var hoseDistance = hoseDistEl ? hoseDistEl.value.trim() : "";
      var waterSource = waterSrcEl ? waterSrcEl.value.trim() : "";
      var siteNotes = notesEl ? notesEl.value.trim() : "";
      var areaSlug = quoteForm.getAttribute("data-area-slug") || "";
      var checkedServices = Array.from(
        document.querySelectorAll('#service-check-group input[type="checkbox"]:checked')
      ).map(function (el) {
        return el.value;
      });
      var checkedSymptoms = Array.from(
        document.querySelectorAll('#symptom-check-group input[type="checkbox"]:checked')
      ).map(function (el) {
        return el.value;
      });

      var digitsOnly = contactPhone.replace(/[\s\-()+]/g, "");
      if (!/^\d{8,12}$/.test(digitsOnly)) {
        showFormError("請輸入有效的聯絡電話或手機號碼（8 至 10 碼數字），方便師傅回電報價。");
        if (phoneEl) phoneEl.focus();
        return;
      }

      if (!location) {
        showFormError("請填寫施作縣市或鄉鎮區（全台各縣市皆可調度服務）。");
        if (locEl) locEl.focus();
        return;
      }

      if (!checkedServices.length) {
        showFormError("請至少點選一項「需求工項」。");
        var firstCheck = document.querySelector('#service-check-group input[type="checkbox"]');
        if (firstCheck) firstCheck.focus();
        return;
      }

      if (contactEmail && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(contactEmail)) {
        showFormError("電子信箱格式有誤，若無需信件回覆可留空。");
        if (emailEl) emailEl.focus();
        return;
      }

      if (companyTaxId && !/^\d{8}$/.test(companyTaxId)) {
        showFormError("統一編號請輸入 8 碼數字（若無需公司報帳可留空）。");
        if (taxIdEl) taxIdEl.focus();
        return;
      }

      if (consentEl && !consentEl.checked) {
        showFormError("請勾選同意《隱私權保護政策暨個人資料蒐集告知聲明》後送出。");
        consentEl.focus();
        return;
      }

      var payload = {
        honey: honey,
        contactPhone: contactPhone,
        location: location,
        areaSlug: areaSlug,
        serviceTypes: checkedServices,
        symptoms: checkedSymptoms,
        accessHeight: accessHeight,
        hoseDistance: hoseDistance,
        waterSource: waterSource,
        pipeSizeRef: pipeSizeRef,
        contactName: contactName,
        contactEmail: contactEmail,
        companyTaxId: companyTaxId,
        siteType: siteType,
        siteNotes: siteNotes,
        photos: selectedPhotos.slice(),
        video: selectedVideo
      };

      var timestamp = buildTimestamp();
      var originalBtnText = submitBtn ? submitBtn.textContent : "立即送出報修／預約現勘";
      if (submitBtn) {
        submitBtn.disabled = true;
        submitBtn.textContent = "正在準備上傳...";
      }
      setUploadProgress(true, "正在連線雲端派工系統...", 5);

      var savedCloud = false;
      var sentEmail = false;

      try {
        try {
          await saveOrderToSupabase(payload, function (progressMsg, pct) {
            if (submitBtn && progressMsg) submitBtn.textContent = progressMsg;
            setUploadProgress(true, progressMsg, pct !== null && pct !== undefined ? pct : 50);
          });
          savedCloud = true;
        } catch (_cloudErr) {
          savedCloud = false;
        }

        // 雲端成功時已由 Edge Function (dispatch-api) 伺服器端直寄 Gmail 附檔＋推播；僅在雲端離線時才走前端備援寄信
        if (!savedCloud) {
          if (submitBtn) submitBtn.textContent = "正在自動寄送通知信...";
          sentEmail = await fireBackgroundEmailNotification(payload, timestamp);
        }

        if (!savedCloud && !sentEmail) {
          throw new Error("all_channels_failed");
        }

        var mediaSummaryParts = [];
        if (payload.photos.length) {
          var markedN = payload.photos.filter(function (p) {
            return p.hasMarkup;
          }).length;
          mediaSummaryParts.push(
            payload.photos.length + " 張現場照片" + (markedN ? "（含紅圈標註）" : "")
          );
        }
        if (payload.video) {
          mediaSummaryParts.push("1 段現場排水短片");
        }
        var mediaNote = mediaSummaryParts.length
          ? "（已一併傳送 " + mediaSummaryParts.join(" ＋ ") + "）"
          : "";

        var preservedLocation = locEl && locEl.hasAttribute("data-prefill") ? locEl.getAttribute("data-prefill") : "";
        quoteForm.reset();
        if (locEl && preservedLocation) locEl.value = preservedLocation;
        selectedPhotos = [];
        renderPhotoPreviews();
        clearSelectedVideo();

        if (resultTitle) resultTitle.textContent = "報修／現勘單已建檔成功！";
        if (resultDesc) {
          var lineHref = escapeHtml(CFG.lineUrl || "https://lin.ee/78j4KvY");
          resultDesc.innerHTML =
            "您的需求" +
            escapeHtml(mediaNote) +
            '已即時寫入嵹基派工系統並自動通報工程團隊，師傅將儘速回電聯繫；急件亦可直撥 <a class="mono" href="tel:0978771779"><strong>0978-771-779</strong></a> 或 <a href="' +
            lineHref +
            '" target="_blank" rel="noopener noreferrer" style="color:#059669;font-weight:800;">點此加 LINE 官方帳號對話</a>。';
        }
        if (resultPanel) {
          resultPanel.hidden = false;
          resultPanel.scrollIntoView({ behavior: "smooth", block: "nearest" });
        }
      } catch (_err) {
        showFormError(
          "目前網路連線不穩暫時無法送出，請直接點擊撥打專線 0978-771-779 由專人立即為您安排。"
        );
      } finally {
        setTimeout(function () {
          setUploadProgress(false, "", 0);
        }, 800);
        if (submitBtn) {
          submitBtn.disabled = false;
          submitBtn.textContent = originalBtnText;
        }
      }
    });
  }

  /* ------------------------------------------------------------------------
     9. 底部輕量隱私提示條
     ------------------------------------------------------------------------ */
  var noticeBanner = document.getElementById("notice-banner");
  var noticeDismissBtn = document.getElementById("notice-dismiss-btn");

  if (noticeBanner && noticeDismissBtn) {
    var dismissed = false;
    try {
      dismissed = window.localStorage.getItem(CFG.noticeStorageKey) === "1";
    } catch (_e) {
      dismissed = false;
    }

    if (!dismissed) {
      noticeBanner.hidden = false;
    }

    noticeDismissBtn.addEventListener("click", function () {
      noticeBanner.hidden = true;
      try {
        window.localStorage.setItem(CFG.noticeStorageKey, "1");
      } catch (_e) {}
    });
  }
})();
