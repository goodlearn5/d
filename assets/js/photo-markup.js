/**
 * 嵹基環保清潔工程 — 現場照片「手指畫紅圈／箭頭＋比例標籤」標註畫布模組 (Photo Markup)
 * 支援手機觸控與滑鼠 Pointer Events、白邊高對比紅線（深色污泥／暗管亦清晰可見）、
 * 復原上一步、清除重畫，並直接燒錄輸出壓縮後 JPEG File。
 */
(function (global) {
  "use strict";

  var modalEl = null;
  var canvasEl = null;
  var ctx = null;
  var baseImg = null;
  var currentTool = "pen"; // "pen" | "arrow"
  var actions = []; // [{ type: 'pen', points: [...] }, { type: 'arrow', from, to }, { type: 'tag', text }]
  var activeTag = "";
  var activeAction = null;
  var isDrawing = false;
  var onSaveCallback = null;
  var currentQuality = 0.84;

  var QUICK_TAGS = [
    "堵死冒水點",
    "人孔／清潔口位置",
    "約寶特瓶粗 2-3吋",
    "約碗公大 4-6吋",
    "工程車可停此處"
  ];

  function ensureModal() {
    if (modalEl) return;

    var wrap = document.createElement("div");
    wrap.className = "markup-modal";
    wrap.id = "photo-markup-modal";
    wrap.hidden = true;
    wrap.setAttribute("role", "dialog");
    wrap.setAttribute("aria-modal", "true");
    wrap.setAttribute("aria-labelledby", "markup-modal-title");

    var tagsHtml = QUICK_TAGS.map(function (t) {
      return (
        '<button type="button" class="markup-chip" data-markup-tag="' +
        t +
        '">＋ ' +
        t +
        "</button>"
      );
    }).join("");

    wrap.innerHTML =
      '<div class="markup-modal__backdrop" data-markup-close></div>' +
      '<div class="markup-modal__panel">' +
      '  <div class="markup-modal__head">' +
      '    <div>' +
      '      <h4 id="markup-modal-title">手指畫圈標註堵塞位置</h4>' +
      '      <p>直接用手指在照片上畫紅圈或拉箭頭，師傅一眼看懂現場重點</p>' +
      "    </div>" +
      '    <button type="button" class="markup-modal__close" data-markup-close aria-label="關閉標註視窗">✕</button>' +
      "  </div>" +
      '  <div class="markup-toolbar">' +
      '    <div class="markup-toolbar__tools" role="group" aria-label="標註畫筆工具">' +
      '      <button type="button" class="markup-tool-btn is-active" data-tool="pen">紅筆畫圈</button>' +
      '      <button type="button" class="markup-tool-btn" data-tool="arrow">紅箭頭指向</button>' +
      "    </div>" +
      '    <div class="markup-toolbar__edit">' +
      '      <button type="button" class="markup-action-btn" id="markup-undo-btn">復原</button>' +
      '      <button type="button" class="markup-action-btn" id="markup-clear-btn">重畫</button>' +
      "    </div>" +
      "  </div>" +
      '  <div class="markup-canvas-stage">' +
      '    <canvas id="markup-canvas"></canvas>' +
      "  </div>" +
      '  <div class="markup-tags-bar" aria-label="一鍵貼上現場比例與位置說明">' +
      '    <span class="markup-tags-bar__label">點擊加註標籤：</span>' +
      '    <div class="markup-tags-bar__list">' +
      tagsHtml +
      "    </div>" +
      "  </div>" +
      '  <div class="markup-modal__foot">' +
      '    <button type="button" class="btn btn--outline-navy btn--sm" data-markup-close>取消</button>' +
      '    <button type="button" class="btn btn--primary btn--sm" id="markup-save-btn">完成標註並套用</button>' +
      "  </div>" +
      "</div>";

    document.body.appendChild(wrap);
    modalEl = wrap;
    canvasEl = wrap.querySelector("#markup-canvas");
    ctx = canvasEl.getContext("2d");

    // 工具切換
    wrap.querySelectorAll("[data-tool]").forEach(function (btn) {
      btn.addEventListener("click", function () {
        currentTool = btn.getAttribute("data-tool") || "pen";
        wrap.querySelectorAll("[data-tool]").forEach(function (b) {
          b.classList.toggle("is-active", b === btn);
        });
      });
    });

    // 快速標籤貼紙（印在照片左下角高對比資訊條）
    wrap.querySelectorAll("[data-markup-tag]").forEach(function (chip) {
      chip.addEventListener("click", function () {
        var val = chip.getAttribute("data-markup-tag") || "";
        if (activeTag === val) {
          activeTag = "";
        } else {
          activeTag = val;
        }
        syncTagChips();
        redraw();
      });
    });

    // 復原與清除
    wrap.querySelector("#markup-undo-btn").addEventListener("click", function () {
      if (actions.length) {
        actions.pop();
        redraw();
      } else if (activeTag) {
        activeTag = "";
        syncTagChips();
        redraw();
      }
    });

    wrap.querySelector("#markup-clear-btn").addEventListener("click", function () {
      actions = [];
      activeTag = "";
      syncTagChips();
      redraw();
    });

    // 關閉
    wrap.querySelectorAll("[data-markup-close]").forEach(function (el) {
      el.addEventListener("click", closeModal);
    });

    // 儲存
    wrap.querySelector("#markup-save-btn").addEventListener("click", commitSave);

    // Pointer Events 繪圖（相容 iOS / Android 手指觸控與桌機滑鼠）
    canvasEl.addEventListener("pointerdown", handlePointerDown);
    canvasEl.addEventListener("pointermove", handlePointerMove);
    canvasEl.addEventListener("pointerup", handlePointerUp);
    canvasEl.addEventListener("pointercancel", handlePointerUp);
  }

  function syncTagChips() {
    if (!modalEl) return;
    modalEl.querySelectorAll("[data-markup-tag]").forEach(function (chip) {
      var isSel = chip.getAttribute("data-markup-tag") === activeTag;
      chip.classList.toggle("is-active", isSel);
    });
  }

  function getCanvasCoords(ev) {
    var rect = canvasEl.getBoundingClientRect();
    var scaleX = canvasEl.width / (rect.width || 1);
    var scaleY = canvasEl.height / (rect.height || 1);
    return {
      x: (ev.clientX - rect.left) * scaleX,
      y: (ev.clientY - rect.top) * scaleY
    };
  }

  function handlePointerDown(ev) {
    if (!baseImg) return;
    ev.preventDefault();
    try {
      canvasEl.setPointerCapture(ev.pointerId);
    } catch (_e) {}

    isDrawing = true;
    var pt = getCanvasCoords(ev);
    if (currentTool === "arrow") {
      activeAction = { type: "arrow", from: pt, to: pt };
    } else {
      activeAction = { type: "pen", points: [pt] };
    }
    redraw();
  }

  function handlePointerMove(ev) {
    if (!isDrawing || !activeAction) return;
    ev.preventDefault();
    var pt = getCanvasCoords(ev);
    if (activeAction.type === "arrow") {
      activeAction.to = pt;
    } else {
      activeAction.points.push(pt);
    }
    redraw();
  }

  function handlePointerUp(ev) {
    if (!isDrawing || !activeAction) return;
    ev.preventDefault();
    isDrawing = false;

    if (activeAction.type === "arrow") {
      var dx = activeAction.to.x - activeAction.from.x;
      var dy = activeAction.to.y - activeAction.from.y;
      if (Math.hypot(dx, dy) > 12) {
        actions.push(activeAction);
      }
    } else if (activeAction.points.length > 2) {
      actions.push(activeAction);
    }
    activeAction = null;
    redraw();
  }

  function drawPenStroke(points, unit) {
    if (!points || points.length < 2) return;
    ctx.lineCap = "round";
    ctx.lineJoin = "round";

    // 外層白色高對比光暈，確保在深黑水溝與污泥背景上依然銳利清晰
    ctx.beginPath();
    ctx.moveTo(points[0].x, points[0].y);
    for (var i = 1; i < points.length; i++) {
      ctx.lineTo(points[i].x, points[i].y);
    }
    ctx.strokeStyle = "rgba(255, 255, 255, 0.94)";
    ctx.lineWidth = Math.max(8, unit * 11);
    ctx.stroke();

    // 內層鮮紅標註線
    ctx.beginPath();
    ctx.moveTo(points[0].x, points[0].y);
    for (var j = 1; j < points.length; j++) {
      ctx.lineTo(points[j].x, points[j].y);
    }
    ctx.strokeStyle = "#ef4444";
    ctx.lineWidth = Math.max(5, unit * 6.5);
    ctx.stroke();
  }

  function drawArrow(from, to, unit) {
    var dx = to.x - from.x;
    var dy = to.y - from.y;
    var dist = Math.hypot(dx, dy);
    if (dist < 6) return;

    var angle = Math.atan2(dy, dx);
    var headLen = Math.max(22, unit * 28);

    function strokeArrow(color, width) {
      ctx.save();
      ctx.strokeStyle = color;
      ctx.lineWidth = width;
      ctx.lineCap = "round";
      ctx.lineJoin = "round";

      ctx.beginPath();
      ctx.moveTo(from.x, from.y);
      ctx.lineTo(to.x, to.y);
      ctx.stroke();

      ctx.beginPath();
      ctx.moveTo(
        to.x - headLen * Math.cos(angle - Math.PI / 6),
        to.y - headLen * Math.sin(angle - Math.PI / 6)
      );
      ctx.lineTo(to.x, to.y);
      ctx.lineTo(
        to.x - headLen * Math.cos(angle + Math.PI / 6),
        to.y - headLen * Math.sin(angle + Math.PI / 6)
      );
      ctx.stroke();
      ctx.restore();
    }

    strokeArrow("rgba(255, 255, 255, 0.96)", Math.max(9, unit * 11.5));
    strokeArrow("#ef4444", Math.max(5, unit * 6.8));
  }

  function drawStampTag(tagText, unit) {
    if (!tagText) return;
    var fontSize = Math.round(Math.max(18, unit * 22));
    ctx.save();
    ctx.font = "800 " + fontSize + 'px "Noto Sans TC", sans-serif';
    var label = "現場標註：" + tagText;
    var padX = Math.round(fontSize * 0.75);
    var padY = Math.round(fontSize * 0.5);
    var textWidth = ctx.measureText(label).width;
    var boxW = Math.min(canvasEl.width - 24, textWidth + padX * 2);
    var boxH = fontSize + padY * 2;
    var x = 14;
    var y = canvasEl.height - boxH - 14;

    ctx.fillStyle = "rgba(220, 38, 38, 0.94)";
    ctx.strokeStyle = "#ffffff";
    ctx.lineWidth = Math.max(2, unit * 2.5);
    ctx.beginPath();
    if (ctx.roundRect) {
      ctx.roundRect(x, y, boxW, boxH, 10);
    } else {
      ctx.rect(x, y, boxW, boxH);
    }
    ctx.fill();
    ctx.stroke();

    ctx.fillStyle = "#ffffff";
    ctx.textBaseline = "middle";
    ctx.fillText(label, x + padX, y + boxH / 2);
    ctx.restore();
  }

  function redraw() {
    if (!ctx || !baseImg) return;
    ctx.clearRect(0, 0, canvasEl.width, canvasEl.height);
    ctx.drawImage(baseImg, 0, 0, canvasEl.width, canvasEl.height);

    var unit = Math.max(canvasEl.width, canvasEl.height) / 960;
    var list = activeAction ? actions.concat([activeAction]) : actions;

    list.forEach(function (act) {
      if (act.type === "arrow") {
        drawArrow(act.from, act.to, unit);
      } else if (act.type === "pen") {
        drawPenStroke(act.points, unit);
      }
    });

    if (activeTag) {
      drawStampTag(activeTag, unit);
    }
  }

  function closeModal() {
    if (!modalEl) return;
    modalEl.hidden = true;
    document.body.style.overflow = "";
    isDrawing = false;
    activeAction = null;
  }

  function commitSave() {
    if (!canvasEl || !onSaveCallback) {
      closeModal();
      return;
    }
    redraw();
    var hasAnyAnnotation = actions.length > 0 || Boolean(activeTag);
    var dataUrl = canvasEl.toDataURL("image/jpeg", currentQuality);
    var chosenTag = activeTag;

    canvasEl.toBlob(
      function (blob) {
        if (blob && onSaveCallback) {
          onSaveCallback({
            blob: blob,
            dataUrl: dataUrl,
            sizeKb: Math.max(1, Math.round(blob.size / 1024)),
            hasMarkup: hasAnyAnnotation,
            tag: chosenTag
          });
        }
        closeModal();
      },
      "image/jpeg",
      currentQuality
    );
  }

  /**
   * 開啟照片標註畫布
   * @param {Object} photoItem - 具有 originalDataUrl (或 dataUrl)、markupActions、markupTag 等屬性
   * @param {Function} onSave - 回傳標註後影像資料
   */
  function openPhotoMarkup(photoItem, onSave) {
    ensureModal();
    onSaveCallback = onSave;

    var sourceUrl = photoItem.originalDataUrl || photoItem.dataUrl;
    actions = Array.isArray(photoItem.markupActions)
      ? JSON.parse(JSON.stringify(photoItem.markupActions))
      : [];
    activeTag = photoItem.markupTag || "";
    syncTagChips();

    var img = new Image();
    img.onload = function () {
      baseImg = img;
      canvasEl.width = img.naturalWidth || img.width;
      canvasEl.height = img.naturalHeight || img.height;
      redraw();
      modalEl.hidden = false;
      document.body.style.overflow = "hidden";
    };
    img.src = sourceUrl;
  }

  // 讓外部能保留 actions 以便二次編輯復原
  global.JiangjiPhotoMarkup = {
    open: function (photoItem, onSave) {
      openPhotoMarkup(photoItem, function (result) {
        result.markupActions = JSON.parse(JSON.stringify(actions));
        result.markupTag = activeTag;
        onSave(result);
      });
    }
  };
})(window);
