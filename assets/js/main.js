/**
 * 嵹基環保清潔工程官方網站互動腳本
 * 包含：行動版選單、Before/After 滑桿、無聲實測短片控制、核心工項 Tabs、
 *       一鍵複製、現場照片自動壓縮上傳（最多 3 張）、純背景自動通報（Gmail + LINE 官方帳號）
 */

(function () {
  "use strict";

  const SITE_CONFIG = {
    companyName: "嵹基環保清潔工程",
    taxId: "61536769",
    phoneRaw: "0978771779",
    phoneFormatted: "0978-771-779",
    recipientEmail: "love1981700305@gmail.com",
    // 自動通報通道優先順序：
    // 1) customAppsScriptUrl：填入部署 scripts/gmail-auto-mailer.gs 後的 Web App 網址，
    //    即可同時自動寄送 Gmail（含照片附件）＋推播 LINE 官方帳號（圖文同步）
    customAppsScriptUrl: "https://script.google.com/macros/s/AKfycbwghRPML-5g30IQo4g97PuejZS6Esvfk3VU6dC_x83VieOH8CmiEDOUpcEupfh-EgHY/exec",
    // 2) web3formsAccessKey（選用備援：只寄 Email，支援附檔）
    web3formsAccessKey: "",
    // 3) 預設開箱即用：FormSubmit AJAX 自動寄送 Gmail（支援 multipart/form-data 附照片）
    formSubmitAjaxUrl: "https://formsubmit.co/ajax/love1981700305@gmail.com",
    maxPhotos: 3,
    maxPhotoEdgePx: 1280,
    photoJpegQuality: 0.8,
    noticeStorageKey: "jiangji_notice_dismissed_v1"
  };

  /* ------------------------------------------------------------------------
     1. 行動版選單抽屜控制
     ------------------------------------------------------------------------ */
  const menuBtn = document.getElementById("menu-toggle-btn");
  const mobileDrawer = document.getElementById("mobile-drawer");

  if (menuBtn && mobileDrawer) {
    menuBtn.addEventListener("click", function () {
      const isOpen = mobileDrawer.classList.toggle("is-open");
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
  document.querySelectorAll(".ba-slider").forEach(function (slider) {
    const range = slider.querySelector(".ba-slider__range");
    if (!range) return;

    function updatePosition(val) {
      const clamped = Math.max(0, Math.min(100, Number(val)));
      slider.style.setProperty("--pos", clamped + "%");
    }

    updatePosition(range.value);
    range.addEventListener("input", function () {
      updatePosition(range.value);
    });
  });

  /* ------------------------------------------------------------------------
     2.5 無聲循環實測短片播放／暫停控制（尊重 prefers-reduced-motion）
     ------------------------------------------------------------------------ */
  const prefersReducedMotion =
    window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  document.querySelectorAll(".video-card").forEach(function (card) {
    const video = card.querySelector("video");
    const toggleBtn = card.querySelector(".video-card__toggle");
    if (!video || !toggleBtn) return;

    function syncLabel() {
      const isPaused = video.paused;
      toggleBtn.textContent = isPaused ? "播放" : "暫停";
      toggleBtn.setAttribute("aria-pressed", String(!isPaused));
    }

    if (prefersReducedMotion) {
      video.removeAttribute("autoplay");
      video.pause();
    }
    syncLabel();

    toggleBtn.addEventListener("click", function () {
      if (video.paused) {
        const playPromise = video.play();
        if (playPromise && typeof playPromise.catch === "function") {
          playPromise.catch(function () {});
        }
      } else {
        video.pause();
      }
      syncLabel();
    });

    video.addEventListener("play", syncLabel);
    video.addEventListener("pause", syncLabel);
  });

  /* ------------------------------------------------------------------------
     3. 核心服務 6 大工項互動頁籤 (Tabs) 與快速跳轉聯動
     ------------------------------------------------------------------------ */
  const tabButtons = Array.from(document.querySelectorAll('.service-tab-btn[role="tab"]'));
  const tabPanels = Array.from(document.querySelectorAll('.service-panel[role="tabpanel"]'));

  function activateServiceTab(targetTabId) {
    if (!tabButtons.length) return;
    tabButtons.forEach(function (btn) {
      const isMatch = btn.id === targetTabId;
      btn.setAttribute("aria-selected", String(isMatch));
      btn.tabIndex = isMatch ? 0 : -1;
    });
    tabPanels.forEach(function (panel) {
      const ownerId = panel.getAttribute("aria-labelledby");
      panel.hidden = ownerId !== targetTabId;
    });
  }

  if (tabButtons.length && tabPanels.length) {
    tabButtons.forEach(function (btn, idx) {
      btn.addEventListener("click", function () {
        activateServiceTab(btn.id);
      });

      btn.addEventListener("keydown", function (event) {
        let nextIdx = null;
        if (event.key === "ArrowRight") nextIdx = (idx + 1) % tabButtons.length;
        if (event.key === "ArrowLeft") nextIdx = (idx - 1 + tabButtons.length) % tabButtons.length;
        if (nextIdx !== null) {
          event.preventDefault();
          const nextBtn = tabButtons[nextIdx];
          activateServiceTab(nextBtn.id);
          nextBtn.focus();
        }
      });
    });

    document.querySelectorAll("[data-jump-tab]").forEach(function (link) {
      link.addEventListener("click", function () {
        const targetTab = link.getAttribute("data-jump-tab");
        if (targetTab) activateServiceTab(targetTab);
      });
    });
  }

  document.querySelectorAll("[data-preset-service]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      const serviceVal = btn.getAttribute("data-preset-service");
      if (!serviceVal) return;
      const checkbox = document.querySelector(
        '#service-check-group input[type="checkbox"][value="' + serviceVal + '"]'
      );
      if (checkbox) {
        checkbox.checked = true;
      }
    });
  });

  /* ------------------------------------------------------------------------
     4. 共用剪貼簿複製函式（商工登記統編一鍵複製）
     ------------------------------------------------------------------------ */
  function copyTextToClipboard(text) {
    if (navigator.clipboard && window.isSecureContext) {
      return navigator.clipboard.writeText(text);
    }
    return new Promise(function (resolve, reject) {
      const textarea = document.createElement("textarea");
      textarea.value = text;
      textarea.setAttribute("readonly", "");
      textarea.style.position = "fixed";
      textarea.style.left = "-9999px";
      document.body.appendChild(textarea);
      textarea.select();
      try {
        const ok = document.execCommand("copy");
        document.body.removeChild(textarea);
        if (ok) resolve();
        else reject(new Error("execCommand failed"));
      } catch (err) {
        document.body.removeChild(textarea);
        reject(err);
      }
    });
  }

  document.querySelectorAll("[data-copy-target]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      const targetId = btn.getAttribute("data-copy-target");
      const targetEl = document.getElementById(targetId);
      if (!targetEl) return;

      const originalLabel = btn.textContent;
      const value = targetEl.textContent.trim();

      copyTextToClipboard(value)
        .then(function () {
          btn.classList.add("is-copied");
          btn.textContent = "已複製";
          setTimeout(function () {
            btn.classList.remove("is-copied");
            btn.textContent = originalLabel;
          }, 2000);
        })
        .catch(function () {
          btn.textContent = "請手動選取";
        });
    });
  });

  /* ------------------------------------------------------------------------
     5. 現場照片選取／拖放與 Canvas 自動壓縮預覽（最多 3 張）
     ------------------------------------------------------------------------ */
  const photoDropzone = document.getElementById("photo-dropzone");
  const photoInput = document.getElementById("site-photos");
  const photoPreviewList = document.getElementById("photo-preview-list");
  const photoStatus = document.getElementById("photo-upload-status");
  let selectedPhotos = [];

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
      const reader = new FileReader();
      reader.onerror = function () {
        reject(new Error("讀取圖片失敗"));
      };
      reader.onload = function (ev) {
        const img = new Image();
        img.onerror = function () {
          reject(new Error("不支援的圖片格式（建議上傳 JPG / PNG / WebP）"));
        };
        img.onload = function () {
          let w = img.naturalWidth || img.width;
          let h = img.naturalHeight || img.height;
          const maxEdge = SITE_CONFIG.maxPhotoEdgePx;
          if (w > maxEdge || h > maxEdge) {
            if (w >= h) {
              h = Math.round((h * maxEdge) / w);
              w = maxEdge;
            } else {
              w = Math.round((w * maxEdge) / h);
              h = maxEdge;
            }
          }

          const canvas = document.createElement("canvas");
          canvas.width = w;
          canvas.height = h;
          const ctx = canvas.getContext("2d");
          ctx.fillStyle = "#ffffff";
          ctx.fillRect(0, 0, w, h);
          ctx.drawImage(img, 0, 0, w, h);

          const dataUrl = canvas.toDataURL("image/jpeg", SITE_CONFIG.photoJpegQuality);
          const base64 = dataUrl.split(",")[1] || "";
          canvas.toBlob(
            function (blob) {
              if (!blob) {
                reject(new Error("圖片壓縮失敗"));
                return;
              }
              const safeName = "現場照片_" + indexLabel + ".jpg";
              const compressedFile = new File([blob], safeName, { type: "image/jpeg" });
              resolve({
                name: safeName,
                mimeType: "image/jpeg",
                sizeKb: Math.max(1, Math.round(blob.size / 1024)),
                dataUrl: dataUrl,
                base64: base64,
                file: compressedFile
              });
            },
            "image/jpeg",
            SITE_CONFIG.photoJpegQuality
          );
        };
        img.src = ev.target.result;
      };
      reader.readAsDataURL(file);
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
      const wrap = document.createElement("div");
      wrap.className = "photo-thumb";

      const img = document.createElement("img");
      img.src = item.dataUrl;
      img.alt = "現場照片預覽 " + (idx + 1);

      const sizeTag = document.createElement("span");
      sizeTag.className = "photo-thumb__size";
      sizeTag.textContent = item.sizeKb + " KB";

      const rmBtn = document.createElement("button");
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
      wrap.appendChild(sizeTag);
      wrap.appendChild(rmBtn);
      photoPreviewList.appendChild(wrap);
    });

    const totalKb = selectedPhotos.reduce(function (sum, p) {
      return sum + p.sizeKb;
    }, 0);
    setPhotoStatus(
      "已準備 " +
        selectedPhotos.length +
        " / " +
        SITE_CONFIG.maxPhotos +
        " 張照片（自動壓縮後總計約 " +
        totalKb +
        " KB）"
    );
  }

  async function handleIncomingFiles(fileList) {
    if (!fileList || !fileList.length) return;
    const remaining = SITE_CONFIG.maxPhotos - selectedPhotos.length;
    if (remaining <= 0) {
      setPhotoStatus("最多可上傳 " + SITE_CONFIG.maxPhotos + " 張現場照片，請先移除舊照片再選取。");
      return;
    }

    const incoming = Array.from(fileList)
      .filter(function (f) {
        return f && f.type && f.type.startsWith("image/");
      })
      .slice(0, remaining);

    if (!incoming.length) {
      setPhotoStatus("請選擇圖片檔案（JPG、PNG、HEIC/WebP）。");
      return;
    }

    setPhotoStatus("正在最佳化壓縮照片...");
    for (let i = 0; i < incoming.length; i++) {
      try {
        const compressed = await compressImageFile(
          incoming[i],
          String(selectedPhotos.length + 1)
        );
        selectedPhotos.push(compressed);
      } catch (err) {
        setPhotoStatus(err.message || "部分照片無法處理，請改選 JPG 或 PNG。");
      }
    }
    renderPhotoPreviews();
  }

  if (photoInput) {
    photoInput.addEventListener("change", function () {
      handleIncomingFiles(photoInput.files);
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
        handleIncomingFiles(e.dataTransfer.files);
      }
    });
  }

  /* ------------------------------------------------------------------------
     6. 線上預約／現場勘查回報表單（純背景自動通報 Gmail ＋ LINE 官方帳號）
     ------------------------------------------------------------------------ */
  const quoteForm = document.getElementById("quote-form");
  const submitBtn = document.getElementById("quote-submit-btn");
  const errorBox = document.getElementById("form-error-box");
  const errorMsg = document.getElementById("form-error-msg");
  const resultPanel = document.getElementById("form-result");
  const resultTitle = document.getElementById("form-result-title");
  const resultDesc = document.getElementById("form-result-desc");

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

  function buildTimestamp() {
    const now = new Date();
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

  function buildEmailSubject(data) {
    const photoBadge = data.photos.length ? " [附" + data.photos.length + "張照]" : "";
    return (
      "【嵹基官網現勘回報】" +
      data.location +
      "｜" +
      data.serviceTypes.join("、") +
      "（" +
      data.contactName +
      "）" +
      photoBadge
    );
  }

  async function sendReportAutomatically(data, timestamp) {
    const subject = buildEmailSubject(data);
    const serviceText = data.serviceTypes.join("、");

    // 通道 1：Google Apps Script（同時自動寄送 Gmail 附照片 ＋ 推播 LINE 官方帳號圖文）
    // 若 Apps Script 權限尚未設為「任何人」而導致失敗，將自動降級至 FormSubmit 確保不漏單
    if (SITE_CONFIG.customAppsScriptUrl) {
      try {
        const response = await fetch(SITE_CONFIG.customAppsScriptUrl, {
          method: "POST",
          headers: { "Content-Type": "text/plain;charset=utf-8" },
          body: JSON.stringify({
            to: SITE_CONFIG.recipientEmail,
            subject: subject,
            timestamp: timestamp,
            contactName: data.contactName,
            contactPhone: data.contactPhone,
            contactEmail: data.contactEmail || "未填寫",
            location: data.location,
            siteType: data.siteType,
            serviceTypes: serviceText,
            siteNotes: data.siteNotes || "無",
            photos: data.photos.map(function (p, i) {
              return {
                name: "現場照片_" + (i + 1) + ".jpg",
                mimeType: p.mimeType,
                base64: p.base64
              };
            })
          })
        });
        if (!response.ok) {
          throw new Error("Apps Script HTTP " + response.status);
        }
        const resJson = await response.json().catch(function () {
          return {};
        });
        if (resJson && resJson.ok === false) {
          throw new Error(resJson.error || "Apps Script 處理失敗");
        }
        return { ok: true, lineSent: Boolean(resJson.lineSent) };
      } catch (_gasErr) {
        // 靜默降級至下方備援通道（FormSubmit Gmail 附檔）
      }
    }

    // 通道 2：Web3Forms（選用）
    if (SITE_CONFIG.web3formsAccessKey) {
      const w3Data = new FormData();
      w3Data.append("access_key", SITE_CONFIG.web3formsAccessKey);
      w3Data.append("subject", subject);
      w3Data.append("from_name", SITE_CONFIG.companyName + "官網表單");
      if (data.contactEmail) w3Data.append("replyto", data.contactEmail);
      w3Data.append("送出時間", timestamp);
      w3Data.append("聯絡人／單位", data.contactName);
      w3Data.append("聯絡電話", data.contactPhone);
      w3Data.append("客戶信箱", data.contactEmail || "未填寫");
      w3Data.append("施作地區", data.location);
      w3Data.append("施作場域", data.siteType);
      w3Data.append("需求工項", serviceText);
      w3Data.append("現場狀況補充", data.siteNotes || "無");
      data.photos.forEach(function (p, idx) {
        w3Data.append("attachment_" + (idx + 1), p.file, p.name);
      });

      const response = await fetch("https://api.web3forms.com/submit", {
        method: "POST",
        body: w3Data
      });
      const resultJson = await response.json().catch(function () {
        return {};
      });
      if (response.ok && resultJson.success) {
        return { ok: true };
      }
      throw new Error(resultJson.message || "Web3Forms HTTP " + response.status);
    }

    // 通道 3：預設 FormSubmit AJAX（multipart/form-data 自動附帶現場照片寄至 Gmail）
    const isHttpEnv =
      window.location.protocol === "http:" || window.location.protocol === "https:";
    if (!isHttpEnv) {
      return { ok: false, reason: "file_protocol" };
    }

    const formData = new FormData();
    formData.append("_subject", subject);
    formData.append("_template", "table");
    formData.append("_captcha", "false");
    formData.append("_honey", data.honey);
    if (data.contactEmail) {
      formData.append("_replyto", data.contactEmail);
    }
    formData.append("送出時間", timestamp);
    formData.append("聯絡人／單位", data.contactName);
    formData.append("聯絡電話", data.contactPhone);
    formData.append("客戶信箱", data.contactEmail || "未填寫");
    formData.append("施作地區", data.location);
    formData.append("施作場域", data.siteType);
    formData.append("需求工項", serviceText);
    formData.append("上傳照片張數", data.photos.length + " 張");
    formData.append("現場狀況補充", data.siteNotes || "無");

    // 不手動設定 Content-Type，交由瀏覽器自動帶入 multipart/form-data boundary
    data.photos.forEach(function (p, idx) {
      formData.append("attachment_" + (idx + 1), p.file, "現場照片_" + (idx + 1) + ".jpg");
    });

    const response = await fetch(SITE_CONFIG.formSubmitAjaxUrl, {
      method: "POST",
      headers: {
        Accept: "application/json"
      },
      body: formData
    });

    const resultJson = await response.json().catch(function () {
      return {};
    });
    const isSuccess = resultJson.success === true || resultJson.success === "true";

    if (response.ok && isSuccess) {
      return { ok: true };
    }

    const msgText = String(resultJson.message || "");
    if (/activat/i.test(msgText)) {
      return { ok: false, reason: "activation_pending" };
    }

    throw new Error(msgText || "HTTP " + response.status);
  }

  if (quoteForm) {
    quoteForm.addEventListener("submit", async function (event) {
      event.preventDefault();
      clearFormError();
      if (resultPanel) resultPanel.hidden = true;

      const honey = (document.getElementById("form-honey") || { value: "" }).value.trim();
      if (honey) {
        return;
      }

      const contactName = document.getElementById("contact-name").value.trim();
      const contactPhone = document.getElementById("contact-phone").value.trim();
      const contactEmail = document.getElementById("contact-email").value.trim();
      const location = document.getElementById("location").value.trim();
      const siteType = document.getElementById("site-type").value.trim();
      const checkedServices = Array.from(
        document.querySelectorAll('#service-check-group input[type="checkbox"]:checked')
      ).map(function (el) {
        return el.value;
      });
      const siteNotes = document.getElementById("site-notes").value.trim();
      const consentChecked = document.getElementById("privacy-consent").checked;

      if (!contactName) {
        showFormError("請填寫「聯絡人稱謂／單位」。");
        document.getElementById("contact-name").focus();
        return;
      }

      const digitsOnly = contactPhone.replace(/[\s\-()+]/g, "");
      if (!/^\d{8,12}$/.test(digitsOnly)) {
        showFormError("請輸入有效的台灣聯絡電話或手機號碼（8 至 10 碼數字）。");
        document.getElementById("contact-phone").focus();
        return;
      }

      if (contactEmail && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(contactEmail)) {
        showFormError("電子信箱格式不正確，若暫不提供可留空。");
        document.getElementById("contact-email").focus();
        return;
      }

      if (!siteType) {
        showFormError("請選擇「施作場域類型」。");
        document.getElementById("site-type").focus();
        return;
      }

      if (!location) {
        showFormError("請填寫「施作縣市與鄉鎮區」，以便評估派工車程。");
        document.getElementById("location").focus();
        return;
      }

      if (!checkedServices.length) {
        showFormError("請至少勾選一項「您的需求工項」。");
        const firstCheckbox = document.querySelector('#service-check-group input[type="checkbox"]');
        if (firstCheckbox) firstCheckbox.focus();
        return;
      }

      if (!consentChecked) {
        showFormError("依《個人資料保護法》規定，請勾選同意《隱私權保護政策暨個人資料蒐集告知聲明》後再繼續。");
        document.getElementById("privacy-consent").focus();
        return;
      }

      const payload = {
        honey: honey,
        serviceTypes: checkedServices,
        siteType: siteType,
        location: location,
        contactName: contactName,
        contactPhone: contactPhone,
        contactEmail: contactEmail,
        siteNotes: siteNotes,
        photos: selectedPhotos.slice()
      };

      const timestamp = buildTimestamp();
      const originalBtnText = submitBtn ? submitBtn.textContent : "立即送出預約單";
      if (submitBtn) {
        submitBtn.disabled = true;
        submitBtn.textContent = payload.photos.length
          ? "正在自動傳送資料與現場照片..."
          : "正在自動傳送...";
      }

      try {
        const outcome = await sendReportAutomatically(payload, timestamp);
        if (outcome.ok) {
          const uploadedCount = payload.photos.length;
          quoteForm.reset();
          selectedPhotos = [];
          renderPhotoPreviews();

          if (resultTitle) resultTitle.textContent = "回報單已成功送出！";
          if (resultDesc) {
            const photoNote = uploadedCount
              ? "（含 " + uploadedCount + " 張現場照片）"
              : "";
            resultDesc.innerHTML =
              "系統已自動將您的現勘回報" +
              photoNote +
              '通報至本工程行，專人將儘速與您電話聯繫；如有緊急搶修需求，歡迎直接致電 <a class="mono" href="tel:0978771779"><strong>0978-771-779</strong></a>。';
          }
          if (resultPanel) {
            resultPanel.hidden = false;
            resultPanel.scrollIntoView({ behavior: "smooth", block: "nearest" });
          }
        } else if (outcome.reason === "file_protocol") {
          showFormError(
            "無法於本機直接雙擊檔案（file://）狀態下自動寄信：請透過網站伺服器（http://localhost 或正式網址）開啟本頁，或設定 Google Apps Script 端點即可全自動寄送。"
          );
        } else if (outcome.reason === "activation_pending") {
          showFormError(
            "收件信箱尚未完成首次啟用確認：系統已自動寄出一次性啟用確認信，請於收信後點擊 Activate Form 完成啟用，之後所有預約單皆會自動寄達。"
          );
        }
      } catch (_err) {
        showFormError(
          "網路連線異常暫時無法自動送出，請稍後再試或直接致電 0978-771-779 由專人為您登記安排。"
        );
      } finally {
        if (submitBtn) {
          submitBtn.disabled = false;
          submitBtn.textContent = originalBtnText;
        }
      }
    });
  }

  /* ------------------------------------------------------------------------
     7. 底部合規告知條
     ------------------------------------------------------------------------ */
  const noticeBanner = document.getElementById("notice-banner");
  const noticeDismissBtn = document.getElementById("notice-dismiss-btn");

  if (noticeBanner && noticeDismissBtn) {
    let dismissed = false;
    try {
      dismissed = window.localStorage.getItem(SITE_CONFIG.noticeStorageKey) === "1";
    } catch (_e) {
      dismissed = false;
    }

    if (!dismissed) {
      noticeBanner.hidden = false;
    }

    noticeDismissBtn.addEventListener("click", function () {
      noticeBanner.hidden = true;
      try {
        window.localStorage.setItem(SITE_CONFIG.noticeStorageKey, "1");
      } catch (_e) {
        // 忽略無痕模式儲存限制
      }
    });
  }
})();
