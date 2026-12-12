(function () {
  "use strict";

  const STREAM_CATALOG = [
    { id: "all", label: "All Streams", totalPlanned: 2842 },
    { id: "medicine", label: "Medicine & Clinical Care", totalPlanned: 229 },
    { id: "biology-genetics", label: "Biology & Living Systems", totalPlanned: 230 },
    { id: "neuroscience", label: "Brain & Neuroscience", totalPlanned: 227 },
    { id: "earth-climate", label: "Earth, Quakes & Climate", totalPlanned: 235 },
    { id: "physics", label: "Physics & Space", totalPlanned: 269 },
    { id: "chemistry", label: "Chemistry & Clean Energy", totalPlanned: 232 },
    { id: "computer-science", label: "Computing & Codes", totalPlanned: 249 },
    { id: "materials", label: "Materials & Devices", totalPlanned: 237 },
    { id: "mathematics", label: "Mathematics", totalPlanned: 251 },
    { id: "economics", label: "Economics & Networks", totalPlanned: 227 },
    { id: "ai-solved-science", label: "AI & Research Methods", totalPlanned: 226 },
    { id: "engineering", label: "Engineering & Sensors", totalPlanned: 230 }
  ];

  const ASSET_BASE =
    typeof window.CLOVER_ATLAS_BASE === "string" && /^https:\/\/[A-Za-z0-9_.:/-]+$/.test(window.CLOVER_ATLAS_BASE)
      ? window.CLOVER_ATLAS_BASE.replace(/\/?$/, "/")
      : "";

  function resolveAsset(p) {
    const s = String(p || "");
    if (/^https?:\/\//i.test(s)) return s;
    if (s.indexOf("..") !== -1) return ASSET_BASE + "assets/robo_clover.png";
    return ASSET_BASE ? ASSET_BASE + s.replace(/^\//, "") : s;
  }

  let PAPERS = Array.isArray(window.ATLAS_PAPERS) ? window.ATLAS_PAPERS : [];
  let FULL_INDEX = Array.isArray(window.ATLAS_INDEX_2842) ? window.ATLAS_INDEX_2842 : [];
  const STREAM_LABEL_BY_ID = Object.create(null);
  STREAM_CATALOG.forEach(function (s) {
    STREAM_LABEL_BY_ID[s.id] = s.label;
  });
  const PAPER_BY_ID = Object.create(null);
  const STREAM_CHUNK_LOADED = Object.create(null);
  function indexPapers(arr) {
    PAPERS = arr;
    arr.forEach(function (p) {
      PAPER_BY_ID[p.id] = p;
    });
  }
  indexPapers(PAPERS);

  const state = {
    activeStream: "all",
    activePaperId: PAPERS[0] ? PAPERS[0].id : "paracetamol",
    query: "",
    view: "browse", // 'browse' | 'article' | 'index'
    feedLimit: 25,
    catalogStream: "all",
    catalogQuery: "",
    catalogLimit: 50
  };

  // DOM Elements
  const streamListEl = document.getElementById("stream-list");
  const pilotCountPillEl = document.getElementById("pilot-count-pill");
  const paperListEl = document.getElementById("paper-list");
  const feedTitleEl = document.getElementById("feed-title");
  const searchInputEl = document.getElementById("nav-search-input");
  const searchClearEl = document.getElementById("nav-search-clear");
  const viewBrowseEl = document.getElementById("view-browse");
  const viewArticleEl = document.getElementById("view-article");
  const viewIndexEl = document.getElementById("view-index");
  const viewTeamEl = document.getElementById("view-team");
  const leftSidebarEl = document.getElementById("left-sidebar");
  const mobileNavToggleEl = document.getElementById("mobile-nav-toggle");
  const welcomeBackdropEl = document.getElementById("welcome-backdrop");

  // Article View Elements
  const articleStreamTagEl = document.getElementById("article-stream-tag");
  const articleTopJumpEl = document.getElementById("article-top-jump");
  const articleTitleEl = document.getElementById("article-title");
  const articleDekEl = document.getElementById("article-dek");
  const articleHeroImgEl = document.getElementById("article-hero-img");
  const articleHeroCaptionEl = document.getElementById("article-hero-caption");
  const articleBodyEl = document.getElementById("article-body");
  const articleOriginalLinksEl = document.getElementById("article-original-links");
  const articlePrimaryBtnEl = document.getElementById("article-primary-btn");

  const ALLOWED_TAGS = new Set([
    "H2", "H3", "P", "UL", "OL", "LI", "STRONG", "EM", "B", "I", "CODE", "SUP", "SUB", "BR",
    "DIV", "SPAN", "TABLE", "THEAD", "TBODY", "TR", "TH", "TD", "A"
  ]);
  const ALLOWED_CLASSES = new Set([
    "evidence-table-wrap", "evidence-table", "muted", "callout-safety", "reference-list"
  ]);

  function sanitizeFragment(htmlString) {
    const parser = new DOMParser();
    const doc = parser.parseFromString("<div>" + (htmlString || "") + "</div>", "text/html");
    const root = doc.body.firstElementChild;
    const frag = document.createDocumentFragment();

    function cloneSafe(node) {
      if (node.nodeType === Node.TEXT_NODE) {
        return document.createTextNode(node.nodeValue);
      }
      if (node.nodeType !== Node.ELEMENT_NODE) {
        return null;
      }
      const tag = node.tagName.toUpperCase();
      if (!ALLOWED_TAGS.has(tag)) {
        const subFrag = document.createDocumentFragment();
        Array.from(node.childNodes).forEach(function (ch) {
          const clean = cloneSafe(ch);
          if (clean) subFrag.appendChild(clean);
        });
        return subFrag;
      }
      const el = document.createElement(tag.toLowerCase());
      if (node.className) {
        const safeClasses = String(node.className)
          .split(/\s+/)
          .filter(function (c) { return ALLOWED_CLASSES.has(c); });
        if (safeClasses.length) el.className = safeClasses.join(" ");
      }
      if (tag === "A") {
        const href = node.getAttribute("href") || "";
        if (/^https?:\/\//i.test(href)) {
          el.setAttribute("href", href);
          el.setAttribute("target", "_blank");
          el.setAttribute("rel", "noopener noreferrer");
        }
      }
      Array.from(node.childNodes).forEach(function (ch) {
        const clean = cloneSafe(ch);
        if (clean) el.appendChild(clean);
      });
      return el;
    }

    if (root) {
      Array.from(root.childNodes).forEach(function (ch) {
        const clean = cloneSafe(ch);
        if (clean) frag.appendChild(clean);
      });
    }
    return frag;
  }

  function sourceHostBadge(url, rawLabel) {
    const u = String(url || "").toLowerCase();
    const l = String(rawLabel || "").toLowerCase();
    if (u.indexOf("clinicaltrials.gov") !== -1) return "Trial ↗";
    if (u.indexOf("pmc.ncbi.nlm.nih.gov") !== -1) return "PMC ↗";
    if (u.indexOf("pubmed.ncbi.nlm.nih.gov") !== -1) return "PubMed ↗";
    if (u.indexOf("arxiv.org/pdf") !== -1) return "PDF ↗";
    if (u.indexOf("arxiv.org") !== -1) return "arXiv ↗";
    if (u.indexOf("nasa.gov") !== -1) return "NASA ↗";
    if (u.indexOf("github.com") !== -1) return l.indexOf("audit") !== -1 ? "Audit ↗" : "Data ↗";
    if (u.indexOf("doi.org") !== -1) return "DOI ↗";
    return "Paper ↗";
  }

  function cleanSourceTitle(rawLabel) {
    let s = String(rawLabel || "")
      .replace(/^Original Paper:\s*/i, "")
      .replace(/\s*\((?:PMID|PMC|NCT|arXiv|DOI|OPEN-WORLD)[^)]*\)/gi, "")
      .replace(/\s*\(\d{4}\.\d+\)/g, "")
      .trim();
    if (s.length > 36 && s.indexOf(",") !== -1) {
      const parts = s.split(",").map(function (p) { return p.trim(); });
      if (parts.length >= 3) {
        s = parts[0] + " · " + parts[parts.length - 1];
      }
    }
    return s;
  }

  function countForStream(streamId) {
    if (streamId === "all") return PAPERS.length;
    let n = 0;
    for (let i = 0; i < PAPERS.length; i++) {
      if (PAPERS[i].stream === streamId) n++;
    }
    return n;
  }

  function closeMobileNav() {
    leftSidebarEl.classList.remove("is-open");
    mobileNavToggleEl.setAttribute("aria-expanded", "false");
  }

  function renderStreams() {
    if (pilotCountPillEl) {
      pilotCountPillEl.textContent = PAPERS.length + " Live";
    }
    streamListEl.textContent = "";
    STREAM_CATALOG.forEach(function (stream) {
      const liveCount = countForStream(stream.id);
      const li = document.createElement("li");
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "stream-btn";
      if (state.view === "browse" && state.activeStream === stream.id) {
        btn.classList.add("is-active");
      }
      if (liveCount === 0) {
        btn.classList.add("is-queued");
      }

      const nameSpan = document.createElement("span");
      nameSpan.textContent = stream.label;

      const badgeSpan = document.createElement("span");
      badgeSpan.className = "stream-badge" + (liveCount > 0 ? " is-live" : "");
      badgeSpan.textContent = liveCount > 0 ? String(liveCount) : "Next";

      btn.appendChild(nameSpan);
      btn.appendChild(badgeSpan);

      btn.addEventListener("click", function () {
        state.activeStream = stream.id;
        state.feedLimit = 25;
        navigateTo("browse", null, true);
        closeMobileNav();
      });

      li.appendChild(btn);
      streamListEl.appendChild(li);
    });
  }

  function buildPaperCard(paper) {
    const card = document.createElement("article");
    card.className = "paper-card";
    card.tabIndex = 0;
    card.setAttribute("role", "link");
    card.setAttribute("aria-label", "Read full article: " + paper.title);

    const media = document.createElement("div");
    media.className = "paper-card-media";
    const img = document.createElement("img");
    img.src = resolveAsset(paper.image);
    img.alt = paper.imageAlt || paper.title;
    img.width = 768;
    img.height = 576;
    img.loading = "lazy";
    media.appendChild(img);

    const content = document.createElement("div");
    content.className = "paper-card-content";

    const meta = document.createElement("div");
    meta.className = "paper-card-meta";
    const streamSpan = document.createElement("span");
    streamSpan.textContent = paper.streamLabel;
    const sep = document.createElement("span");
    sep.className = "meta-sep";
    sep.textContent = "·";
    const secSpan = document.createElement("span");
    secSpan.className = "meta-secondary";
    secSpan.textContent = paper.metaSecondary || "";
    meta.appendChild(streamSpan);
    meta.appendChild(sep);
    meta.appendChild(secSpan);

    const title = document.createElement("h2");
    title.className = "paper-card-title";
    title.textContent = paper.title;

    const brief = document.createElement("p");
    brief.className = "paper-card-brief";
    brief.textContent = paper.brief;

    const ul = document.createElement("ul");
    ul.className = "paper-card-points";
    const pts = paper.points || [];
    pts.forEach(function (pt, idx) {
      const li = document.createElement("li");
      li.appendChild(document.createTextNode(pt));
      if (idx === pts.length - 1) {
        li.appendChild(document.createTextNode(" "));
        const readMoreInline = document.createElement("a");
        readMoreInline.href = "?paper=" + encodeURIComponent(paper.id);
        readMoreInline.className = "read-more-inline";
        readMoreInline.textContent = "Read more →";
        readMoreInline.addEventListener("click", function (e) {
          e.preventDefault();
          e.stopPropagation();
          navigateTo("article", paper.id, true);
        });
        li.appendChild(readMoreInline);
      }
      ul.appendChild(li);
    });

    const footer = document.createElement("div");
    footer.className = "paper-card-footer";

    const origWrap = document.createElement("div");
    origWrap.className = "card-original-links";
    const srcHeader = document.createElement("div");
    srcHeader.className = "card-sources-heading";
    srcHeader.textContent = "Primary Sources";
    origWrap.appendChild(srcHeader);

    (paper.originalPapers || []).slice(0, 3).forEach(function (src) {
      const a = document.createElement("a");
      a.href = src.url;
      a.target = "_blank";
      a.rel = "noopener noreferrer";
      a.className = "original-paper-link";
      a.title = src.label;

      const titleSpan = document.createElement("span");
      titleSpan.className = "source-row-title";
      titleSpan.textContent = cleanSourceTitle(src.label);

      const hostSpan = document.createElement("span");
      hostSpan.className = "source-row-host";
      hostSpan.textContent = sourceHostBadge(src.url, src.label);

      a.appendChild(titleSpan);
      a.appendChild(hostSpan);
      a.addEventListener("click", function (e) {
        e.stopPropagation();
      });
      origWrap.appendChild(a);
    });

    footer.appendChild(origWrap);

    content.appendChild(meta);
    content.appendChild(title);
    content.appendChild(brief);
    content.appendChild(ul);

    card.appendChild(media);
    card.appendChild(content);
    card.appendChild(footer);

    card.addEventListener("click", function () {
      const sel = window.getSelection && window.getSelection().toString();
      if (sel && sel.length > 0) return;
      navigateTo("article", paper.id, true);
    });

    card.addEventListener("keydown", function (e) {
      if (e.key === "Enter" || e.key === " ") {
        if (e.target && e.target.tagName === "A") return;
        e.preventDefault();
        navigateTo("article", paper.id, true);
      }
    });

    return card;
  }

  function renderBrowseFeed() {
    paperListEl.textContent = "";
    const activeObj = STREAM_CATALOG.find(function (s) {
      return s.id === state.activeStream;
    }) || STREAM_CATALOG[0];

    feedTitleEl.textContent = activeObj.label;

    const q = state.query.trim().toLowerCase();
    const filtered = PAPERS.filter(function (p) {
      const sOk = state.activeStream === "all" || p.stream === state.activeStream;
      if (!sOk) return false;
      if (!q) return true;
      const hay = (
        (p.title || "") + " " +
        (p.streamLabel || "") + " " +
        (p.brief || "") + " " +
        (p.points || []).join(" ") + " " +
        (p.searchText || "")
      ).toLowerCase();
      return hay.indexOf(q) !== -1;
    });

    if (filtered.length > 0) {
      const visibleSlice = filtered.slice(0, state.feedLimit);
      visibleSlice.forEach(function (p) {
        paperListEl.appendChild(buildPaperCard(p));
      });
      if (filtered.length > state.feedLimit) {
        const moreWrap = document.createElement("div");
        moreWrap.className = "catalog-more-wrap";
        const moreBtn = document.createElement("button");
        moreBtn.type = "button";
        moreBtn.className = "back-link";
        moreBtn.textContent =
          "Show more papers (" + visibleSlice.length + " of " + filtered.length + " shown)";
        moreBtn.addEventListener("click", function () {
          state.feedLimit += 25;
          renderBrowseFeed();
        });
        moreWrap.appendChild(moreBtn);
        paperListEl.appendChild(moreWrap);
      }
    }

    // When searching, also check the remaining 2,832 indexed papers so users see what is in the 2,842 catalog!
    if (q) {
      const liveIds = new Set(filtered.map(function (p) { return p.record_id; }));
      const indexHits = FULL_INDEX.filter(function (row) {
        if (liveIds.has(row[0])) return false;
        if (state.activeStream !== "all" && row[1] !== state.activeStream) return false;
        const hay = (row[0] + " " + (STREAM_LABEL_BY_ID[row[1]] || row[1]) + " " + row[3]).toLowerCase();
        return hay.indexOf(q) !== -1;
      });

      if (indexHits.length > 0) {
        const box = document.createElement("div");
        box.className = "search-index-matches";
        const h3 = document.createElement("h3");
        h3.textContent = indexHits.length + " matching " + (indexHits.length === 1 ? "study" : "studies") + " in our 2,842-paper index";
        const sub = document.createElement("p");
        sub.textContent = "Full plain-English articles for these indexed studies are queued next — you can open their original papers directly right now:";
        box.appendChild(h3);
        box.appendChild(sub);

        const list = document.createElement("div");
        list.className = "catalog-list";
        indexHits.slice(0, 12).forEach(function (row) {
          list.appendChild(buildCatalogRow(row));
        });
        box.appendChild(list);
        paperListEl.appendChild(box);
        return;
      }

      if (filtered.length === 0) {
        const empty = document.createElement("div");
        empty.className = "pilot-notice-card";
        const h3 = document.createElement("h3");
        h3.textContent = "\"" + state.query + "\" is not in our 2,842-paper index yet";
        const p = document.createElement("p");
        p.textContent =
          "Global science has over 200 million papers; Clover Atlas currently indexes 2,842 verified studies across 12 streams (screened from 11,416 candidates). You can browse what is available in our index or add any peer-reviewed paper in this exact format using our open Python script.";
        const btnWrap = document.createElement("div");
        btnWrap.className = "script-box-actions";

        const idxBtn = document.createElement("button");
        idxBtn.type = "button";
        idxBtn.className = "btn-primary-link";
        idxBtn.style.border = "none";
        idxBtn.style.cursor = "pointer";
        idxBtn.textContent = "Browse 2,842 index & Add a paper →";
        idxBtn.addEventListener("click", function () {
          navigateTo("index", null, true);
        });

        const clearBtn = document.createElement("button");
        clearBtn.type = "button";
        clearBtn.className = "back-link";
        clearBtn.textContent = "Clear search";
        clearBtn.addEventListener("click", function () {
          state.query = "";
          searchInputEl.value = "";
          searchClearEl.hidden = true;
          renderBrowseFeed();
        });

        btnWrap.appendChild(idxBtn);
        btnWrap.appendChild(clearBtn);
        empty.appendChild(h3);
        empty.appendChild(p);
        empty.appendChild(btnWrap);
        paperListEl.appendChild(empty);
      }
      return;
    }

    if (filtered.length > 0) {
      return;
    }

    const empty = document.createElement("div");
    empty.className = "pilot-notice-card";
    const h3 = document.createElement("h3");
    h3.textContent = activeObj.totalPlanned + " Indexed Papers in " + activeObj.label;
    const p = document.createElement("p");
    p.textContent =
      "All " + activeObj.totalPlanned + " verified studies in " + activeObj.label +
      " are already in our 2,842-paper index while their full plain-English articles roll out.";
    const openIdx = document.createElement("button");
    openIdx.type = "button";
    openIdx.className = "btn-primary-link";
    openIdx.style.border = "none";
    openIdx.style.cursor = "pointer";
    openIdx.textContent = "Browse all " + activeObj.totalPlanned + " " + activeObj.label + " titles →";
    openIdx.addEventListener("click", function () {
      state.catalogStream = state.activeStream;
      state.catalogLimit = 50;
      navigateTo("index", null, true);
    });
    empty.appendChild(h3);
    empty.appendChild(p);
    empty.appendChild(openIdx);
    paperListEl.appendChild(empty);
  }

  function svgEl(tag, attrs) {
    const el = document.createElementNS("http://www.w3.org/2000/svg", tag);
    if (attrs) {
      Object.keys(attrs).forEach(function (k) {
        el.setAttribute(k, String(attrs[k]));
      });
    }
    return el;
  }

  function buildDataChart(spec) {
    if (!spec || !spec.kind) return null;

    const wrap = document.createElement("figure");
    wrap.className = "atlas-chart-card";

    const head = document.createElement("div");
    head.className = "atlas-chart-head";
    const h3 = document.createElement("h3");
    h3.className = "atlas-chart-title";
    h3.textContent = spec.title || "";
    head.appendChild(h3);
    if (spec.subtitle) {
      const sub = document.createElement("p");
      sub.className = "atlas-chart-sub";
      sub.textContent = spec.subtitle;
      head.appendChild(sub);
    }
    wrap.appendChild(head);

    if (spec.kind === "line") {
      // Legend row
      const legend = document.createElement("div");
      legend.className = "atlas-chart-legend";
      (spec.series || []).forEach(function (s) {
        const item = document.createElement("span");
        item.className = "legend-item";
        const sw = document.createElement("span");
        sw.className = "legend-swatch" + (s.dashed ? " is-dashed" : "");
        sw.style.borderColor = s.color || "#1b5e46";
        if (!s.dashed) sw.style.backgroundColor = s.color || "#1b5e46";
        const lbl = document.createElement("span");
        lbl.textContent = s.name;
        item.appendChild(sw);
        item.appendChild(lbl);
        legend.appendChild(item);
      });
      wrap.appendChild(legend);

      const W = 680;
      const H = 250;
      const padL = 58;
      const padR = 26;
      const padT = 20;
      const padB = 42;
      const plotW = W - padL - padR;
      const plotH = H - padT - padB;
      const xLabels = spec.xLabels || [];
      const yMin = typeof spec.yMin === "number" ? spec.yMin : 0;
      const yMax = typeof spec.yMax === "number" ? spec.yMax : 1;

      const svg = svgEl("svg", {
        viewBox: "0 0 " + W + " " + H,
        class: "atlas-svg",
        role: "img",
        "aria-label": spec.title || "Data chart"
      });

      // Horizontal grid lines (4 ticks)
      for (let t = 0; t <= 4; t++) {
        const frac = t / 4;
        const val = yMin + frac * (yMax - yMin);
        const y = padT + plotH - frac * plotH;
        svg.appendChild(svgEl("line", {
          x1: padL, y1: y.toFixed(1), x2: W - padR, y2: y.toFixed(1),
          stroke: t === 0 ? "#bfb7a6" : "#e6e0d2",
          "stroke-width": "1"
        }));
        const yt = svgEl("text", {
          x: padL - 8, y: (y + 4).toFixed(1),
          "text-anchor": "end",
          fill: "#5b6b62",
          "font-size": "11",
          "font-family": "Plus Jakarta Sans, sans-serif"
        });
        yt.textContent = Number(val.toFixed(2)).toString();
        svg.appendChild(yt);
      }

      // X labels
      const nX = Math.max(1, xLabels.length);
      xLabels.forEach(function (xl, i) {
        const x = nX === 1 ? padL + plotW / 2 : padL + (i / (nX - 1)) * plotW;
        const xt = svgEl("text", {
          x: x.toFixed(1), y: H - 14,
          "text-anchor": i === 0 ? "start" : (i === nX - 1 ? "end" : "middle"),
          fill: "#5b6b62",
          "font-size": "11",
          "font-family": "Plus Jakarta Sans, sans-serif"
        });
        xt.textContent = xl;
        svg.appendChild(xt);
      });

      // Series polylines & dots
      (spec.series || []).forEach(function (s) {
        const pts = (s.values || []).map(function (v, i) {
          const x = nX === 1 ? padL + plotW / 2 : padL + (i / (nX - 1)) * plotW;
          const clamped = Math.max(yMin, Math.min(yMax, v));
          const y = padT + plotH - ((clamped - yMin) / Math.max(1e-9, yMax - yMin)) * plotH;
          return { x: x, y: y, v: v };
        });
        const dAttr = pts.map(function (p, i) {
          return (i === 0 ? "M " : " L ") + p.x.toFixed(1) + " " + p.y.toFixed(1);
        }).join("");
        const pathAttrs = {
          d: dAttr,
          fill: "none",
          stroke: s.color || "#1b5e46",
          "stroke-width": s.dashed ? "2" : "2.8",
          "stroke-linecap": "round",
          "stroke-linejoin": "round"
        };
        if (s.dashed) pathAttrs["stroke-dasharray"] = "6 5";
        svg.appendChild(svgEl("path", pathAttrs));

        if (!s.dashed) {
          pts.forEach(function (p, idx) {
            svg.appendChild(svgEl("circle", {
              cx: p.x.toFixed(1), cy: p.y.toFixed(1), r: "4",
              fill: "#fffefb", stroke: s.color || "#1b5e46", "stroke-width": "2.2"
            }));
            if (nX <= 4 || idx === 0 || idx === pts.length - 1) {
              const vt = svgEl("text", {
                x: p.x.toFixed(1),
                y: (p.y - 9).toFixed(1),
                "text-anchor": idx === 0 ? "start" : (idx === pts.length - 1 ? "end" : "middle"),
                fill: s.color || "#14231b",
                "font-size": "11",
                "font-weight": "600",
                "font-family": "Plus Jakarta Sans, sans-serif"
              });
              vt.textContent = String(p.v);
              svg.appendChild(vt);
            }
          });
        }
      });

      wrap.appendChild(svg);
    } else if (spec.kind === "paired-bars") {
      const list = document.createElement("div");
      list.className = "paired-bars-list";
      (spec.groups || []).forEach(function (g) {
        const block = document.createElement("div");
        block.className = "paired-group";
        const gl = document.createElement("div");
        gl.className = "paired-group-title";
        gl.textContent = g.label;
        block.appendChild(gl);

        const maxG = Math.max(g.aVal, g.bVal, 0.001) * 1.12;
        [
          { lbl: g.aLabel, val: g.aVal, color: "#1b5e46" },
          { lbl: g.bLabel, val: g.bVal, color: "#9c8d76" }
        ].forEach(function (row) {
          const rEl = document.createElement("div");
          rEl.className = "bar-row";
          const nameEl = document.createElement("span");
          nameEl.className = "bar-row-label";
          nameEl.textContent = row.lbl;

          const track = document.createElement("div");
          track.className = "bar-track";
          const fill = document.createElement("div");
          fill.className = "bar-fill";
          fill.style.width = Math.max(3, Math.round((row.val / maxG) * 100)) + "%";
          fill.style.backgroundColor = row.color;
          track.appendChild(fill);

          const valEl = document.createElement("span");
          valEl.className = "bar-row-val";
          valEl.textContent = row.val + (g.unit || "");

          rEl.appendChild(nameEl);
          rEl.appendChild(track);
          rEl.appendChild(valEl);
          block.appendChild(rEl);
        });
        list.appendChild(block);
      });
      wrap.appendChild(list);
    } else if (spec.kind === "bars") {
      const list = document.createElement("div");
      list.className = "paired-bars-list";
      const maxV = spec.maxVal || Math.max.apply(null, (spec.bars || []).map(function (b) { return b.value; })) * 1.1;
      (spec.bars || []).forEach(function (b) {
        const block = document.createElement("div");
        block.className = "single-bar-item";
        const top = document.createElement("div");
        top.className = "single-bar-top";
        const lSpan = document.createElement("span");
        lSpan.textContent = b.label;
        const vSpan = document.createElement("strong");
        vSpan.textContent = b.display || String(b.value);
        top.appendChild(lSpan);
        top.appendChild(vSpan);

        const track = document.createElement("div");
        track.className = "bar-track";
        const fill = document.createElement("div");
        fill.className = "bar-fill";
        fill.style.width = Math.max(3, Math.round((b.value / maxV) * 100)) + "%";
        fill.style.backgroundColor = b.color || "#1b5e46";
        track.appendChild(fill);

        block.appendChild(top);
        block.appendChild(track);
        list.appendChild(block);
      });
      wrap.appendChild(list);
    }

    return wrap;
  }

  function renderArticle(paperId) {
    const paper = PAPER_BY_ID[paperId] || PAPERS[0];
    if (!paper) return;
    state.activePaperId = paper.id;

    articleStreamTagEl.textContent = paper.streamLabel;
    const origList = paper.originalPapers || [];
    articleTopJumpEl.href = "#original-papers-end";
    articleTopJumpEl.removeAttribute("target");
    articleTopJumpEl.textContent = "Original papers (" + origList.length + ") ↓";
    articleTitleEl.textContent = paper.title;
    articleDekEl.textContent = paper.dek || paper.brief;
    articleHeroImgEl.src = resolveAsset(paper.image);
    articleHeroImgEl.alt = paper.imageAlt || paper.title;
    articleHeroCaptionEl.textContent = paper.heroCaption || "";

    if (!paper.articleHtml && paper.stream && !STREAM_CHUNK_LOADED[paper.stream]) {
      articleBodyEl.textContent = "Loading full article…";
      fetch((ASSET_BASE || "") + "data/articles/" + encodeURIComponent(paper.stream) + ".json")
        .then(function (r) { return r.json(); })
        .then(function (chunk) {
          STREAM_CHUNK_LOADED[paper.stream] = true;
          Object.keys(chunk || {}).forEach(function (pid) {
            if (PAPER_BY_ID[pid]) {
              Object.assign(PAPER_BY_ID[pid], chunk[pid]);
            }
          });
          if (state.view === "article" && state.activePaperId === paper.id) {
            renderArticle(paper.id);
          }
        })
        .catch(function () {
          articleBodyEl.textContent = "Could not load article body.";
        });
      return;
    }

    articleBodyEl.textContent = "";
    articleBodyEl.appendChild(sanitizeFragment(paper.articleHtml));
    if (paper.chart) {
      const chartNode = buildDataChart(paper.chart);
      const tblWrap = articleBodyEl.querySelector(".evidence-table-wrap");
      if (chartNode && tblWrap && tblWrap.parentNode) {
        tblWrap.parentNode.insertBefore(chartNode, tblWrap);
      } else if (chartNode) {
        articleBodyEl.insertBefore(chartNode, articleBodyEl.firstChild);
      }
    }

    articleOriginalLinksEl.textContent = "";
    origList.forEach(function (src, idx) {
      const a = document.createElement("a");
      a.href = src.url;
      a.target = "_blank";
      a.rel = "noopener noreferrer";
      a.className = "source-chip" + (idx === 0 ? " primary-source" : "");
      a.textContent = src.label + " ↗";
      articleOriginalLinksEl.appendChild(a);
    });

    if (origList[0]) {
      articlePrimaryBtnEl.href = origList[0].url;
      articlePrimaryBtnEl.textContent = "Open " + origList[0].label.replace(/^Original Paper:\s*/i, "") + " ↗";
      articlePrimaryBtnEl.hidden = false;
    } else {
      articlePrimaryBtnEl.hidden = true;
    }
  }

  function buildCatalogRow(row) {
    // row = [record_id, stream, year, title, url, live_slug]
    const div = document.createElement("div");
    div.className = "catalog-row";

    const left = document.createElement("div");
    left.className = "catalog-row-left";
    const tSpan = document.createElement("span");
    tSpan.className = "catalog-row-title";
    tSpan.textContent = row[3];
    const mSpan = document.createElement("span");
    mSpan.className = "catalog-row-meta";
    mSpan.textContent = (STREAM_LABEL_BY_ID[row[1]] || row[1]) + " · " + row[0] + " · " + row[2];
    left.appendChild(tSpan);
    left.appendChild(mSpan);

    const actions = document.createElement("div");
    actions.className = "catalog-row-actions";
    if (row[5] && PAPER_BY_ID[row[5]]) {
      const liveA = document.createElement("a");
      liveA.href = "?paper=" + encodeURIComponent(row[5]);
      liveA.className = "catalog-live-link";
      liveA.textContent = "Full Article →";
      liveA.addEventListener("click", function (e) {
        e.preventDefault();
        navigateTo("article", row[5], true);
      });
      actions.appendChild(liveA);
    }

    const origA = document.createElement("a");
    origA.href = row[4];
    origA.target = "_blank";
    origA.rel = "noopener noreferrer";
    origA.className = "catalog-orig-link";
    origA.textContent = sourceHostBadge(row[4], row[0]);
    actions.appendChild(origA);

    div.appendChild(left);
    div.appendChild(actions);
    return div;
  }

  let indexInitialized = false;
  function renderIndexView() {
    const funnelHost = document.getElementById("index-funnel-chart");
    const selectEl = document.getElementById("catalog-stream-select");
    const filterEl = document.getElementById("catalog-filter-input");
    const countBarEl = document.getElementById("catalog-count-bar");
    const listEl = document.getElementById("catalog-list");
    const moreBtnEl = document.getElementById("catalog-load-more");

    if (!indexInitialized) {
      indexInitialized = true;
      if (funnelHost) {
        const funnelChart = buildDataChart({
          kind: "bars",
          title: "Selection Funnel: From 11,416 Screened Candidates to 2,842 Indexed Studies",
          subtitle: "Every accepted study passed automated primary-section span grounding and quantitative outcome checks across 12 balanced research streams.",
          bars: [
            { label: "Open-Access Candidate Evaluations Screened (PMC, arXiv, Trials)", value: 11416, display: "11,416 screened", color: "#8c7b65" },
            { label: "Filtered Out by Verification Gates (intro-only or unquantified)", value: 8684, display: "8,684 filtered out", color: "#c26d27" },
            { label: "Accepted Into Clover Science Atlas Index (12 streams, 226–269 each)", value: 2842, display: "2,842 indexed", color: "#1b5e46" }
          ],
          maxVal: 12000
        });
        if (funnelChart) funnelHost.appendChild(funnelChart);
      }

      if (selectEl) {
        STREAM_CATALOG.forEach(function (s) {
          const opt = document.createElement("option");
          opt.value = s.id;
          opt.textContent = s.label + " (" + s.totalPlanned + ")";
          selectEl.appendChild(opt);
        });
        selectEl.addEventListener("change", function () {
          state.catalogStream = selectEl.value;
          state.catalogLimit = 50;
          renderCatalogRows();
        });
      }

      if (filterEl) {
        filterEl.addEventListener("input", function () {
          state.catalogQuery = filterEl.value;
          state.catalogLimit = 50;
          renderCatalogRows();
        });
      }

      if (moreBtnEl) {
        moreBtnEl.addEventListener("click", function () {
          state.catalogLimit += 50;
          renderCatalogRows();
        });
      }
    }

    if (selectEl) selectEl.value = state.catalogStream;
    if (filterEl && filterEl.value !== state.catalogQuery) filterEl.value = state.catalogQuery;

    function renderCatalogRows() {
      const cq = state.catalogQuery.trim().toLowerCase();
      const matched = FULL_INDEX.filter(function (row) {
        if (state.catalogStream !== "all" && row[1] !== state.catalogStream) return false;
        if (!cq) return true;
        return (row[0] + " " + row[3]).toLowerCase().indexOf(cq) !== -1;
      });
      // Sort live full-article items to the top of the filtered view
      matched.sort(function (a, b) {
        const aLive = a[5] ? 1 : 0;
        const bLive = b[5] ? 1 : 0;
        return bLive - aLive;
      });

      const shown = matched.slice(0, state.catalogLimit);
      countBarEl.textContent =
        "Showing " + shown.length + " of " + matched.length + " indexed studies" +
        (state.catalogStream !== "all" ? " in " + (STREAM_LABEL_BY_ID[state.catalogStream] || state.catalogStream) : " across all 12 streams");

      listEl.textContent = "";
      shown.forEach(function (r) {
        listEl.appendChild(buildCatalogRow(r));
      });
      moreBtnEl.hidden = matched.length <= state.catalogLimit;
    }

    renderCatalogRows();
  }

  let teamInitialized = false;
  function renderTeamView() {
    if (teamInitialized) return;
    teamInitialized = true;

    const lifecycleHost = document.getElementById("team-lifecycle-chart");
    if (lifecycleHost) {
      const lc = buildDataChart({
        kind: "bars",
        title: "End-to-End Clover Team Journey Across 11,416 Papers & 6 Rented 4x RTX 3090 Servers",
        subtitle: "Started on 1 server, scaled mid-flight up to 24 engineers as throughput proved out, hired an image specialist, learned from an unaccepted story pass, and shipped 2,842 plain-research articles.",
        bars: [
          { label: "Phase 1 — Open-Access Papers Screened & Grounded (scaled mid-flight up to 24 engineers / 6x 4x3090)", value: 11416, display: "11,416 screened", color: "#8c7b65" },
          { label: "Phase 2 — Dedicated Z-Image-Turbo Specialist (~1.2s per image, loaded only for visual phase)", value: 2882, display: "2,882 visuals", color: "#2d7a5e" },
          { label: "Phase 3 — Story-Writer Attempt (not accepted -> Growth: rework with simplified real paper content)", value: 2842, display: "Reworked ($0 tok fee)", color: "#c26d27" },
          { label: "Phase 4 — Final Plain-Research Articles + Charts (1 -> 10 -> 12 engineers @ 965.1 decode tok/s)", value: 2842, display: "2,842 shipped", color: "#1b5e46" }
        ],
        maxVal: 12000
      });
      if (lc) lifecycleHost.appendChild(lc);
    }

    const speedHost = document.getElementById("team-speed-chart");
    if (speedHost) {
      const sc = buildDataChart({
        kind: "bars",
        title: "Why the Turtle Wins: Wall-Clock Time to Deliver 2,842 Verified Articles",
        subtitle: "Starting slow with 1 -> 10 Clover Cycles and deterministic 0B gates lets the continuous non-batched GPU stream finish ~7x-9x faster than frontier multi-agent pools.",
        bars: [
          { label: "Clover Team Continuous Stream (12x Qwen4-HG4 @ 40.3 papers/min, 2m 52s mid-run node onboarding)", value: 71, display: "~71 min (~1.2 hrs)", color: "#1b5e46" },
          { label: "Clover Visual Specialist Phase (Z-Image-Turbo rendering ~3,000 custom visuals @ ~1.2s/image)", value: 60, display: "~60 min (~1.0 hr)", color: "#2d7a5e" },
          { label: "Frontier Multi-Agents (single 2,842-paper pass w/ tool handoffs & org OTPM rate limits)", value: 570, display: "7.5 – 11+ hrs (450–660m)", color: "#c26d27" }
        ],
        maxVal: 660
      });
      if (sc) speedHost.appendChild(sc);
    }

    const costHost = document.getElementById("team-cost-chart");
    if (costHost) {
      const cc = buildDataChart({
        kind: "bars",
        title: "All-In Cost Comparison: Full Multi-Phase Project (11k Screened, 3k Visuals, Pivot & 2,842 Articles)",
        subtitle: "Includes rented 4x RTX 3090 GPU servers ($0.80-$1.20/hr, $0/1M token fee) plus O(1) Carbon Lead & Opus 5.5 Gatekeeper credits vs. metered frontier multi-agents.",
        bars: [
          { label: "Today's 2,842-Article Rewrite Pass (3x 4x3090 GPU rent ~$3.20 + Carbon & Opus O(1) credits)", value: 22, display: "~$7 – $36 all-in", color: "#1b5e46" },
          { label: "Full 11k -> 3k Lifecycle Across All 6 Rented 4x3090 Nodes + Specialists + Story Pivot", value: 55, display: "~$25 – $60 all-in", color: "#2d7a5e" },
          { label: "Metered Frontier Multi-Agents Alone (150M-250M+ multi-turn tokens + 3k image API calls)", value: 2200, display: "$1,200 – $3,500+", color: "#c26d27" }
        ],
        maxVal: 2500
      });
      if (costHost) costHost.appendChild(cc);
    }
  }

  function syncUrlToState() {
    const params = new URLSearchParams(window.location.search);
    const paper = params.get("paper");
    const view = params.get("view");
    const stream = params.get("stream");
    if (paper && PAPER_BY_ID[paper]) {
      state.view = "article";
      state.activePaperId = paper;
    } else if (view === "index") {
      state.view = "index";
    } else if (view === "team") {
      state.view = "team";
    } else {
      state.view = "browse";
      if (stream) state.activeStream = stream;
    }
  }

  function applyView() {
    viewBrowseEl.hidden = state.view !== "browse";
    viewArticleEl.hidden = state.view !== "article";
    if (viewIndexEl) viewIndexEl.hidden = state.view !== "index";
    if (viewTeamEl) viewTeamEl.hidden = state.view !== "team";

    if (state.view === "article") {
      renderArticle(state.activePaperId);
      const p = PAPER_BY_ID[state.activePaperId];
      document.title = (p ? p.title : "Article") + " — Clover Science Atlas";
    } else if (state.view === "index") {
      renderIndexView();
      document.title = "How We Built This (2,842 Index) — Clover Science Atlas";
    } else if (state.view === "team") {
      renderTeamView();
      document.title = "The Clover Team — Inclusion Over Hype — Clover Science Atlas";
    } else {
      document.title = "Clover Science Atlas";
      renderBrowseFeed();
    }
    renderStreams();
  }

  function navigateTo(targetView, paperId, pushHistory) {
    state.view = targetView;
    if (paperId) state.activePaperId = paperId;
    if (pushHistory && window.history && window.history.pushState) {
      let url = window.location.pathname;
      if (targetView === "article" && state.activePaperId) {
        url += "?paper=" + encodeURIComponent(state.activePaperId);
      } else if (targetView === "index") {
        url += "?view=index";
      } else if (targetView === "team") {
        url += "?view=team";
      } else if (state.activeStream && state.activeStream !== "all") {
        url += "?stream=" + encodeURIComponent(state.activeStream);
      }
      window.history.pushState({ view: targetView, paper: state.activePaperId, stream: state.activeStream }, "", url);
    }
    applyView();
    window.scrollTo({ top: 0, behavior: "instant" in window ? "instant" : "auto" });
  }

  // Welcome Popup Controls
  function openWelcomePopup() {
    welcomeBackdropEl.hidden = false;
    document.getElementById("welcome-enter").focus();
  }

  function closeWelcomePopup() {
    welcomeBackdropEl.hidden = true;
    try {
      sessionStorage.setItem("clover_pilot_welcome_seen", "1");
    } catch (_) {}
  }

  document.getElementById("welcome-enter").addEventListener("click", closeWelcomePopup);
  document.getElementById("welcome-close").addEventListener("click", closeWelcomePopup);
  document.getElementById("open-why-btn").addEventListener("click", openWelcomePopup);
  const openWhyMobile = document.getElementById("open-why-mobile");
  if (openWhyMobile) {
    openWhyMobile.addEventListener("click", function () {
      closeMobileNav();
      openWelcomePopup();
    });
  }
  welcomeBackdropEl.addEventListener("click", function (e) {
    if (e.target === welcomeBackdropEl) {
      closeWelcomePopup();
    }
  });
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape" && !welcomeBackdropEl.hidden) {
      closeWelcomePopup();
    }
  });

  // Left Nav Search Events
  searchInputEl.addEventListener("input", function () {
    state.query = searchInputEl.value;
    searchClearEl.hidden = state.query.length === 0;
    if (state.view !== "browse") {
      navigateTo("browse", null, true);
    } else {
      renderBrowseFeed();
    }
  });

  searchClearEl.addEventListener("click", function () {
    state.query = "";
    searchInputEl.value = "";
    searchClearEl.hidden = true;
    renderBrowseFeed();
    searchInputEl.focus();
  });

  // Navigation Events
  const brandHomeEl = document.getElementById("brand-home");
  if (brandHomeEl) {
    brandHomeEl.addEventListener("click", function (e) {
      e.preventDefault();
      state.activeStream = "all";
      navigateTo("browse", null, true);
      closeMobileNav();
    });
  }

  const articleBackTopEl = document.getElementById("article-back-top");
  if (articleBackTopEl) {
    articleBackTopEl.addEventListener("click", function () {
      navigateTo("browse", null, true);
    });
  }
  const articleBackBottomEl = document.getElementById("article-back-bottom");
  if (articleBackBottomEl) {
    articleBackBottomEl.addEventListener("click", function () {
      navigateTo("browse", null, true);
    });
  }

  const openIndexBtn = document.getElementById("open-index-btn");
  if (openIndexBtn) {
    openIndexBtn.addEventListener("click", function () {
      navigateTo("index", null, true);
    });
  }
  const navOpenIndexBtn = document.getElementById("nav-open-index");
  if (navOpenIndexBtn) {
    navOpenIndexBtn.addEventListener("click", function () {
      closeMobileNav();
      navigateTo("index", null, true);
    });
  }
  const indexBackTop = document.getElementById("index-back-top");
  if (indexBackTop) {
    indexBackTop.addEventListener("click", function () {
      navigateTo("browse", null, true);
    });
  }

  const openTeamBtn = document.getElementById("open-team-btn");
  if (openTeamBtn) {
    openTeamBtn.addEventListener("click", function () {
      navigateTo("team", null, true);
    });
  }
  const teamBackTop = document.getElementById("team-back-top");
  if (teamBackTop) {
    teamBackTop.addEventListener("click", function () {
      navigateTo("browse", null, true);
    });
  }

  mobileNavToggleEl.addEventListener("click", function () {
    const isOpen = leftSidebarEl.classList.toggle("is-open");
    mobileNavToggleEl.setAttribute("aria-expanded", isOpen ? "true" : "false");
  });

  window.addEventListener("popstate", function () {
    syncUrlToState();
    applyView();
  });

  function bootApp() {
    syncUrlToState();
    const params = new URLSearchParams(window.location.search);
    let seenWelcome = false;
    try {
      seenWelcome = sessionStorage.getItem("clover_pilot_welcome_seen") === "1";
    } catch (_) {}

    if ((state.view === "article" || state.view === "team" || state.view === "index") && !params.has("welcome")) {
      welcomeBackdropEl.hidden = true;
    } else if (seenWelcome && !params.has("welcome")) {
      welcomeBackdropEl.hidden = true;
    } else {
      welcomeBackdropEl.hidden = false;
    }
    applyView();
  }

  if (PAPERS.length === 0) {
    fetch((ASSET_BASE || "") + "data/cards_2842.json")
      .then(function (r) { return r.json(); })
      .then(function (cards) {
        indexPapers(cards);
        FULL_INDEX = cards.map(function (c) {
          return [
            c.record_id,
            c.stream,
            2026,
            c.title,
            (c.originalPapers && c.originalPapers[0] && c.originalPapers[0].url) || "https://github.com/santhoshsathish94/clover-science-atlas",
            c.id
          ];
        });
        bootApp();
      })
      .catch(function () {
        bootApp();
      });
  } else {
    bootApp();
  }
})();
