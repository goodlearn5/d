/**
 * 嵹基環保清潔工程官方網站互動腳本
 * 包含：行動版選單、Before/After 拖曳滑桿、核心工項 Tabs、一鍵複製、純背景自動寄信與合規提示
 */

(function () {
  "use strict";

  const SITE_CONFIG = {
    companyName: "嵹基環保清潔工程",
    taxId: "61536769",
    phoneRaw: "0978771779",
    phoneFormatted: "0978-771-779",
    recipientEmail: "love1981700305@gmail.com",
    // 自動發信通道優先順序：
    // 1) customAppsScriptUrl（若部署 scripts/gmail-auto-mailer.gs 後填入 Web App 網址，全環境直寄 Gmail）
    customAppsScriptUrl: "",
    // 2) web3formsAccessKey（若於 web3forms.com 取得免費 Access Key，支援 file:// 與正式網域背景直寄）
    web3formsAccessKey: "",
    // 3) 預設開箱即用：FormSubmit AJAX 自動寄送至 love1981700305@gmail.com
    formSubmitAjaxUrl: "https://formsubmit.co/ajax/love1981700305@gmail.com",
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
     5. 線上預約／現場勘查需求單（純背景自動寄送至 love1981700305@gmail.com）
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
    return (
      "【嵹基官網現勘預約】" +
      data.location +
      "｜" +
      data.serviceTypes.join("、") +
      "（" +
      data.contactName +
      "）"
    );
  }

  async function sendEmailAutomatically(data, timestamp) {
    const subject = buildEmailSubject(data);
    const serviceText = data.serviceTypes.join("、");

    // 通道 1：自建 Google Apps Script Web App（全環境含 file:// 皆可背景直寄 Gmail）
    if (SITE_CONFIG.customAppsScriptUrl) {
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
          siteNotes: data.siteNotes || "無"
        })
      });
      if (!response.ok) {
        throw new Error("Apps Script HTTP " + response.status);
      }
      return { ok: true };
    }

    // 通道 2：Web3Forms（支援 file:// 與任意靜態主機背景直寄）
    if (SITE_CONFIG.web3formsAccessKey) {
      const w3Data = new FormData();
      w3Data.append("access_key", SITE_CONFIG.web3formsAccessKey);
      w3Data.append("subject", subject);
      w3Data.append("from_name", SITE_CONFIG.companyName + "官網表單");
      if (data.contactEmail) {
        w3Data.append("replyto", data.contactEmail);
      }
      w3Data.append("送出時間", timestamp);
      w3Data.append("聯絡人／單位", data.contactName);
      w3Data.append("聯絡電話", data.contactPhone);
      w3Data.append("客戶信箱", data.contactEmail || "未填寫");
      w3Data.append("施作地區", data.location);
      w3Data.append("施作場域", data.siteType);
      w3Data.append("需求工項", serviceText);
      w3Data.append("現場狀況補充", data.siteNotes || "無");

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

    // 通道 3：預設 FormSubmit AJAX（支援 http:// / https://）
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
    formData.append("現場狀況補充", data.siteNotes || "無");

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
        siteNotes: siteNotes
      };

      const timestamp = buildTimestamp();
      const originalBtnText = submitBtn ? submitBtn.textContent : "立即送出預約單";
      if (submitBtn) {
        submitBtn.disabled = true;
        submitBtn.textContent = "正在自動傳送...";
      }

      try {
        const outcome = await sendEmailAutomatically(payload, timestamp);
        if (outcome.ok) {
          quoteForm.reset();
          if (resultTitle) resultTitle.textContent = "預約單已成功送出！";
          if (resultDesc) {
            resultDesc.innerHTML =
              '系統已自動將您的現勘需求寄送至本工程行，專人將儘速與您電話聯繫；如有緊急搶修需求，歡迎直接致電 <a class="mono" href="tel:0978771779"><strong>0978-771-779</strong></a>。';
          }
          if (resultPanel) {
            resultPanel.hidden = false;
            resultPanel.scrollIntoView({ behavior: "smooth", block: "nearest" });
          }
        } else if (outcome.reason === "file_protocol") {
          showFormError(
            "無法於本機直接雙擊檔案（file://）狀態下自動寄信：請透過網站伺服器（http://localhost 或正式網址）開啟本頁，或設定 Google Apps Script／Web3Forms 端點即可全自動寄送。"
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
     6. 底部合規告知條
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
