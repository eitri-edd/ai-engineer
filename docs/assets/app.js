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

  if (!cards.length) return;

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
        ? `Showing ${visibleCount} of ${cards.length} summaries`
        : `${cards.length} ${cards.length === 1 ? "summary" : "summaries"} archived`;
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
})();
