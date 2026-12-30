(() => {
  const meta = document.querySelector('meta[name="color-scheme"]');
  const toggleBtn = document.getElementById("theme-toggle");
  const systemMedia = window.matchMedia("(prefers-color-scheme: dark)");

  function getSystemScheme() {
    return systemMedia.matches ? "dark" : "light";
  }

  function getRenderedScheme() {
    if (meta && (meta.content === "light" || meta.content === "dark")) {
      return meta.content;
    }
    return getSystemScheme();
  }

  function applyScheme(value) {
    if (!meta) return;
    meta.content = value === "light" || value === "dark" ? value : "light dark";
  }

  if (toggleBtn) {
    toggleBtn.addEventListener("click", () => {
      const current = getRenderedScheme();
      const target = current === "dark" ? "light" : "dark";
      const system = getSystemScheme();
      try {
        if (target === system) {
          localStorage.removeItem("color-scheme");
          applyScheme("light dark");
        } else {
          localStorage.setItem("color-scheme", target);
          applyScheme(target);
        }
      } catch (e) {
        applyScheme(target);
      }
    });
  }

  systemMedia.addEventListener("change", () => {
    try {
      if (!localStorage.getItem("color-scheme")) {
        applyScheme("light dark");
      }
    } catch (e) {}
  });

  window.addEventListener("storage", (event) => {
    if (event.key === "color-scheme") {
      applyScheme(event.newValue || "light dark");
    }
  });

  // Search, week & tag filtering on the overview page
  const searchInput = document.getElementById("search-input");
  const weekSelect = document.getElementById("week-select");
  const tagButtons = Array.from(document.querySelectorAll(".tag-chip[data-tag]"));
  const cards = Array.from(document.querySelectorAll(".talk-card"));
  const weekSections = Array.from(document.querySelectorAll(".week-section"));
  const resultsCount = document.getElementById("results-count");
  const clearBtn = document.getElementById("clear-filters");
  const noMatches = document.getElementById("no-matches");

  if (cards.length) {
    let activeTag = "";

    function updateFilter() {
      const query = (searchInput ? searchInput.value : "").trim().toLowerCase();
      const selectedWeek = weekSelect ? weekSelect.value : "";
      let visibleCount = 0;

      for (const card of cards) {
        const haystack = card.dataset.search || "";
        const cardTags = (card.dataset.tags || "").split(",").filter(Boolean);
        const cardWeek = card.dataset.week || "";

        const matchQuery = !query || haystack.includes(query);
        const matchTag = !activeTag || cardTags.includes(activeTag);
        const matchWeek = !selectedWeek || cardWeek === selectedWeek;

        const visible = matchQuery && matchTag && matchWeek;
        card.hidden = !visible;
        if (visible) visibleCount += 1;
      }

      for (const section of weekSections) {
        const hasVisible = section.querySelector(".talk-card:not([hidden])") !== null;
        section.hidden = !hasVisible;
      }

      const hasFilters = Boolean(query || activeTag || selectedWeek);
      if (resultsCount) {
        resultsCount.textContent = hasFilters
          ? `Showing ${visibleCount} of ${cards.length} talks`
          : `${cards.length} ${cards.length === 1 ? "talk" : "talks"}`;
      }
      if (clearBtn) {
        clearBtn.hidden = !hasFilters;
      }
      if (noMatches) {
        noMatches.hidden = visibleCount > 0;
      }
    }

    if (searchInput) {
      searchInput.addEventListener("input", updateFilter);
    }
    if (weekSelect) {
      weekSelect.addEventListener("change", updateFilter);
    }
    for (const btn of tagButtons) {
      btn.addEventListener("click", () => {
        const tag = btn.dataset.tag || "";
        activeTag = activeTag === tag ? "" : tag;
        for (const b of tagButtons) {
          b.setAttribute("aria-pressed", String(b.dataset.tag === activeTag));
        }
        updateFilter();
      });
    }
    if (clearBtn) {
      clearBtn.addEventListener("click", () => {
        if (searchInput) searchInput.value = "";
        if (weekSelect) weekSelect.value = "";
        activeTag = "";
        for (const b of tagButtons) {
          b.setAttribute("aria-pressed", "false");
        }
        updateFilter();
      });
    }
  }

  // Monthly Reflection Slide Deck controller (scroll-snap + keyboard + overview + fullscreen)
  const deckShell = document.getElementById("reflection-deck");
  const deckTrack = document.getElementById("deck-track");
  if (!deckShell || !deckTrack) return;

  const slides = Array.from(deckTrack.querySelectorAll(".slide"));
  if (!slides.length) return;

  const prevBtn = deckShell.querySelector('[data-deck-action="prev"]');
  const nextBtn = deckShell.querySelector('[data-deck-action="next"]');
  const markerNav = deckShell.querySelector(".deck-markers");
  const dockCounter = document.getElementById("deck-dock-counter");
  const dockTitle = document.getElementById("deck-dock-title");
  const liveStatus = document.getElementById("deck-status");
  const sorterToggle = document.getElementById("deck-sorter-toggle");
  const sorterGrid = document.getElementById("deck-sorter");
  const stageWrap = document.getElementById("deck-stage-wrap");
  const deckDock = document.getElementById("deck-dock");
  const fullscreenBtn = document.getElementById("deck-fullscreen-btn");
  const monthSelect = document.getElementById("deck-month-select");
  const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)");

  if (monthSelect) {
    monthSelect.addEventListener("change", () => {
      if (monthSelect.value) {
        window.location.href = monthSelect.value;
      }
    });
  }

  // Build slide marker buttons dynamically from slide metadata
  const markers = [];
  if (markerNav) {
    markerNav.innerHTML = "";
    slides.forEach((slide, idx) => {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "deck-marker";
      const label = slide.dataset.markerName || `Go to slide ${idx + 1}`;
      btn.setAttribute("aria-label", label);
      btn.dataset.slideTarget = String(idx);
      const dot = document.createElement("span");
      dot.className = "deck-marker-dot";
      dot.setAttribute("aria-hidden", "true");
      btn.appendChild(dot);
      btn.addEventListener("click", () => goToSlide(idx));
      markerNav.appendChild(btn);
      markers.push(btn);
    });
  }

  const sorterCards = sorterGrid ? Array.from(sorterGrid.querySelectorAll(".sorter-card")) : [];

  let activeIdx = 0;
  let settledIdx = 0;
  let pendingIdx = null;
  let scrollRaf = null;
  let settleTimer = null;

  function nearestSlideIndex() {
    const trackRect = deckTrack.getBoundingClientRect();
    const trackCenter = trackRect.left + trackRect.width / 2;
    let bestIdx = 0;
    let bestDist = Infinity;
    for (let i = 0; i < slides.length; i += 1) {
      const r = slides[i].getBoundingClientRect();
      const dist = Math.abs(r.left + r.width / 2 - trackCenter);
      if (dist < bestDist) {
        bestDist = dist;
        bestIdx = i;
      }
    }
    return bestIdx;
  }

  function syncTrackHeight(idx) {
    const activeSlide = slides[idx];
    if (!activeSlide) return;
    const h = activeSlide.offsetHeight;
    if (h > 0) {
      deckTrack.style.height = `${h + 6}px`;
    }
  }

  function updateIndicators(idx) {
    activeIdx = idx;
    const total = slides.length;
    const numStr = String(idx + 1).padStart(2, "0");
    const totalStr = String(total).padStart(2, "0");
    if (dockCounter) dockCounter.textContent = `${numStr} / ${totalStr}`;
    if (dockTitle) dockTitle.textContent = slides[idx].dataset.slideTitle || "";
    syncTrackHeight(idx);

    markers.forEach((m, i) => {
      if (i === idx) {
        m.setAttribute("aria-current", "true");
      } else {
        m.removeAttribute("aria-current");
      }
    });
    sorterCards.forEach((c, i) => {
      if (i === idx) {
        c.setAttribute("aria-current", "true");
      } else {
        c.removeAttribute("aria-current");
      }
    });
  }

  window.addEventListener("resize", () => {
    syncTrackHeight(activeIdx);
  });

  function updateNavButtons(idx) {
    const atStart = idx <= 0;
    const atEnd = idx >= slides.length - 1;
    if (prevBtn) {
      const wasFocused = document.activeElement === prevBtn;
      prevBtn.disabled = atStart;
      if (atStart && wasFocused && nextBtn && !nextBtn.disabled) {
        nextBtn.focus();
      }
    }
    if (nextBtn) {
      const wasFocused = document.activeElement === nextBtn;
      nextBtn.disabled = atEnd;
      if (atEnd && wasFocused && prevBtn && !prevBtn.disabled) {
        prevBtn.focus();
      }
    }
  }

  function syncHash(idx) {
    const hash = `#slide-${idx + 1}`;
    if (window.location.hash !== hash) {
      try {
        history.replaceState(null, "", hash);
      } catch (e) {}
    }
  }

  function onScrollSettled(silent) {
    const idx = nearestSlideIndex();
    pendingIdx = null;
    updateIndicators(idx);
    updateNavButtons(idx);
    syncHash(idx);
    if (!silent && idx !== settledIdx && liveStatus) {
      const title = slides[idx].dataset.slideTitle || "";
      liveStatus.textContent = `Slide ${idx + 1} of ${slides.length}${title ? `: ${title}` : ""}`;
    }
    settledIdx = idx;
  }

  function goToSlide(targetIdx, { instant = false, focusHeading = false } = {}) {
    const clamped = Math.max(0, Math.min(slides.length - 1, targetIdx));
    if (sorterGrid && !sorterGrid.hidden) {
      setSorterOpen(false);
    }
    pendingIdx = clamped;
    updateIndicators(clamped);
    updateNavButtons(clamped);

    const targetSlide = slides[clamped];
    const targetLeft = targetSlide.offsetLeft - deckTrack.offsetLeft;
    const behavior = instant || reducedMotion.matches ? "auto" : "smooth";
    deckTrack.scrollTo({ left: targetLeft, behavior });

    if (instant || reducedMotion.matches) {
      onScrollSettled(false);
    }
    if (focusHeading) {
      const h = targetSlide.querySelector("h1, h2");
      if (h) {
        h.setAttribute("tabindex", "-1");
        h.focus({ preventScroll: true });
      }
    }
  }

  function stepSlide(delta) {
    const base = pendingIdx !== null ? pendingIdx : nearestSlideIndex();
    const target = Math.max(0, Math.min(slides.length - 1, base + delta));
    if (target !== base) {
      goToSlide(target);
    }
  }

  if (prevBtn) prevBtn.addEventListener("click", () => stepSlide(-1));
  if (nextBtn) nextBtn.addEventListener("click", () => stepSlide(1));

  // Jump links inside slides (e.g. Slide 2 theme bars)
  deckShell.querySelectorAll("[data-jump-slide]").forEach((el) => {
    el.addEventListener("click", () => {
      const idx = Number.parseInt(el.dataset.jumpSlide || "0", 10);
      if (!Number.isNaN(idx)) {
        goToSlide(idx, { focusHeading: true });
      }
    });
  });

  // Slide sorter toggle
  function setSorterOpen(open) {
    if (!sorterGrid || !stageWrap || !deckDock || !sorterToggle) return;
    sorterGrid.hidden = !open;
    stageWrap.hidden = open;
    deckDock.hidden = open;
    sorterToggle.setAttribute("aria-pressed", String(open));
  }

  if (sorterToggle && sorterGrid) {
    sorterToggle.addEventListener("click", () => {
      setSorterOpen(sorterGrid.hidden);
    });
    sorterCards.forEach((card, idx) => {
      card.addEventListener("click", () => {
        goToSlide(idx, { instant: true, focusHeading: true });
      });
    });
  }

  // Fullscreen presentation toggle
  if (fullscreenBtn) {
    if (!document.fullscreenEnabled || !deckShell.requestFullscreen) {
      fullscreenBtn.hidden = true;
    } else {
      fullscreenBtn.addEventListener("click", () => {
        if (document.fullscreenElement === deckShell) {
          document.exitFullscreen().catch(() => {});
        } else {
          deckShell.requestFullscreen().catch(() => {});
        }
      });
      document.addEventListener("fullscreenchange", () => {
        const isFs = document.fullscreenElement === deckShell;
        fullscreenBtn.setAttribute("aria-pressed", String(isFs));
        const lbl = fullscreenBtn.querySelector(".fs-label");
        if (lbl) lbl.textContent = isFs ? "Exit" : "Present";
        // Re-align snapped slide after viewport geometry changes
        requestAnimationFrame(() => goToSlide(activeIdx, { instant: true }));
      });
    }
  }

  // Scroll listeners: rAF live markers + scrollend (with debounced scroll fallback)
  const supportsScrollEnd = "onscrollend" in window;
  deckTrack.addEventListener(
    "scroll",
    () => {
      if (pendingIdx === null && scrollRaf === null) {
        scrollRaf = requestAnimationFrame(() => {
          scrollRaf = null;
          const idx = nearestSlideIndex();
          if (idx !== activeIdx) {
            updateIndicators(idx);
          }
        });
      }
      if (!supportsScrollEnd) {
        clearTimeout(settleTimer);
        settleTimer = setTimeout(() => onScrollSettled(false), 140);
      }
    },
    { passive: true },
  );

  if (supportsScrollEnd) {
    deckTrack.addEventListener("scrollend", () => onScrollSettled(false));
  }

  // Keyboard navigation (preserves native behavior on form controls, links, and buttons)
  document.addEventListener("keydown", (event) => {
    if (event.metaKey || event.ctrlKey || event.altKey) return;
    const tag = (event.target && event.target.tagName) ? event.target.tagName.toLowerCase() : "";
    if (tag === "input" || tag === "textarea" || tag === "select") return;

    const sorterOpen = Boolean(sorterGrid && !sorterGrid.hidden);

    if (event.key === "Escape" && sorterOpen) {
      event.preventDefault();
      setSorterOpen(false);
      if (sorterToggle) sorterToggle.focus();
      return;
    }

    if (event.key === "g" || event.key === "G") {
      if (sorterToggle) {
        event.preventDefault();
        setSorterOpen(!sorterOpen);
      }
      return;
    }

    if (event.key === "f" || event.key === "F") {
      if (fullscreenBtn && !fullscreenBtn.hidden) {
        event.preventDefault();
        fullscreenBtn.click();
      }
      return;
    }

    if (sorterOpen) return;

    if (event.key === "ArrowRight" || event.key === "PageDown") {
      event.preventDefault();
      stepSlide(1);
    } else if (event.key === "ArrowLeft" || event.key === "PageUp") {
      event.preventDefault();
      stepSlide(-1);
    } else if (event.key === "Home") {
      event.preventDefault();
      goToSlide(0);
    } else if (event.key === "End") {
      event.preventDefault();
      goToSlide(slides.length - 1);
    }
  });

  // Initial sync from URL hash (#slide-N) without live announcement on load
  const hashMatch = /^#slide-(\d+)$/.exec(window.location.hash);
  if (hashMatch) {
    const startIdx = Math.max(0, Math.min(slides.length - 1, Number.parseInt(hashMatch[1], 10) - 1));
    goToSlide(startIdx, { instant: true });
    settledIdx = startIdx;
    if (liveStatus) liveStatus.textContent = "";
  } else {
    updateIndicators(0);
    updateNavButtons(0);
    settledIdx = 0;
  }
})();
