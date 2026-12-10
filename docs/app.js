(function () {
  "use strict";

  var WELCOME_KEY = "clover_atlas_welcome_seen_v2";

  var WALKTHROUGH_BUBBLES = [
    { slide: 0, label: "Tiger & Grass", img: "assets/visuals/story_0_tiger_grass.webp" },
    { slide: 1, label: "Stomach HCl", img: "assets/visuals/story_1_stomach_hcl.webp" },
    { slide: 2, label: "Pure Water", img: "assets/visuals/story_2_pure_water.webp" },
    { slide: 3, label: "Bees & Soil", img: "assets/visuals/story_3_microbes_bees.webp" },
    { slide: 4, label: "1965 Bag", img: "assets/visuals/story_4_reusable_bag.webp" },
    { slide: 5, label: "How to Read", img: "assets/visuals/story_5_clover_atlas.webp" }
  ];

  var FLAGSHIP_VISUALS = {
    "OPEN-WORLD-MED-10": ["assets/visuals/med10_slide1.webp", "assets/visuals/med10_slide2.webp"],
    "OPEN-WORLD-MED-08": ["assets/visuals/med08_slide1.webp", "assets/visuals/med08_slide2.webp"],
    "OPEN-WORLD-CHEM-04": ["assets/visuals/chem04_slide1.webp", "assets/visuals/chem04_slide2.webp"],
    "OPEN-WORLD-PHYS-01": ["assets/visuals/phys01_slide1.webp", "assets/visuals/phys01_slide2.webp"],
    "FMM-3RUNG-LADDER": ["assets/visuals/fmm_slide1.webp", "assets/visuals/fmm_slide2.webp"],
    "GF5-45-6-EXHAUSTIVE": ["assets/visuals/gf5_slide1.webp", "assets/visuals/gf5_slide2.webp"],
    "OPEN-WORLD-EARTH-03": ["assets/visuals/earth03_slide1.webp", "assets/visuals/earth03_slide2.webp"],
    "OPEN-WORLD-CLIM-09": ["assets/visuals/clim09_slide2.webp", "assets/visuals/clim09_slide1.webp"],
    "OPEN-WORLD-BIO-02": ["assets/visuals/bio02_slide1.webp", "assets/visuals/bio02_slide2.webp"],
    "OPEN-WORLD-NET-07": ["assets/visuals/net07_slide1.webp", "assets/visuals/net07_slide2.webp"],
    "AUDIT-2732-PAPERS": ["assets/visuals/audit_slide1.webp", "assets/visuals/audit_slide2.webp"]
  };

  var STREAM_VISUALS = {
    "medicine": "assets/visuals/topic_medicine.webp",
    "biology-genetics": "assets/visuals/topic_biology.webp",
    "chemistry": "assets/visuals/topic_chemistry.webp",
    "physics": "assets/visuals/topic_physics.webp",
    "earth-climate": "assets/visuals/topic_earth.webp",
    "neuroscience": "assets/visuals/topic_neuro.webp",
    "mathematics": "assets/visuals/topic_math.webp",
    "computer-science": "assets/visuals/topic_cs.webp",
    "ai-solved-science": "assets/visuals/topic_ai.webp",
    "materials": "assets/visuals/topic_materials.webp",
    "engineering": "assets/visuals/topic_engineering.webp",
    "economics": "assets/visuals/topic_economics.webp"
  };

  var state = {
    data: null,
    stream: "all",
    kind: "all",
    query: "",
    limit: 48,
    openPostId: null,
    postSlideIdx: 0,
    lastPostTrigger: null,
    telemetryOpen: false,
    slideIndex: 0,
    slideCount: 6
  };

  function el(tag, cls, text) {
    var node = document.createElement(tag);
    if (cls) node.className = cls;
    if (text !== undefined && text !== null) node.textContent = String(text);
    return node;
  }

  function safeUrl(u) {
    var s = String(u || "");
    if (s.indexOf("https://") === 0) return s;
    return "#";
  }

  function safeAsset(p) {
    var s = String(p || "");
    if (/^assets\/[A-Za-z0-9_./-]+$/.test(s) && s.indexOf("..") === -1) return s;
    if (s.indexOf("https://") === 0) return s;
    return "assets/robo_clover.png";
  }

  function visualsForRecord(r) {
    if (r.visual_slides && r.visual_slides.length) {
      return r.visual_slides;
    }
    if (FLAGSHIP_VISUALS[r.id]) {
      return FLAGSHIP_VISUALS[r.id];
    }
    var low = (r.title || "").toLowerCase();
    if (low.indexOf("protein") !== -1 || low.indexOf("enzyme") !== -1 || low.indexOf("peptide") !== -1) {
      return ["assets/visuals/topic_protein.webp", STREAM_VISUALS[r.stream] || "assets/visuals/topic_biology.webp"];
    }
    if (low.indexOf("optic") !== -1 || low.indexOf("photon") !== -1 || low.indexOf("laser") !== -1 || low.indexOf("waveguide") !== -1) {
      return ["assets/visuals/topic_optics.webp", STREAM_VISUALS[r.stream] || "assets/visuals/topic_physics.webp"];
    }
    return [STREAM_VISUALS[r.stream] || "assets/visuals/story_5_clover_atlas.webp"];
  }

  function reviewBadgeSpec(status) {
    if (status === "dual_reviewer_signed_off") {
      return {
        cls: "tag-chip tag-signed",
        shortText: "Dual-Reviewer Signed Off",
        longText: "Dual-Reviewer Signed Off"
      };
    }
    if (status === "automated_gate_sampled_review") {
      return {
        cls: "tag-chip",
        shortText: "4-Pillar Gate (Sampled Review)",
        longText: "4-Pillar Automated Gate (Sampled Audit)"
      };
    }
    return {
      cls: "tag-chip tag-unrev",
      shortText: "Machine-generated, unreviewed",
      longText: "Machine-generated plain translation (unreviewed — verify Layer 2 & source)"
    };
  }

  function filteredRecords() {
    if (!state.data) return [];
    var q = state.query.trim().toLowerCase();
    return state.data.records.filter(function (r) {
      if (state.stream !== "all" && r.stream !== state.stream) return false;
      if (state.kind === "turtle_only") {
        if (!r.turtle_plain && r.kind !== "flagship_audit") return false;
      } else if (state.kind !== "all" && r.kind !== state.kind) {
        return false;
      }
      if (!q) return true;
      if (r.title.toLowerCase().indexOf(q) !== -1) return true;
      if (r.id.toLowerCase().indexOf(q) !== -1) return true;
      if ((r.lens_one_line || "").toLowerCase().indexOf(q) !== -1) return true;
      var sents = r.story_sentences || [];
      for (var i = 0; i < sents.length; i++) {
        if ((sents[i].text || "").toLowerCase().indexOf(q) !== -1) return true;
      }
      var evs = r.evidence_items || [];
      for (var j = 0; j < evs.length; j++) {
        if ((evs[j].detail || "").toLowerCase().indexOf(q) !== -1) return true;
      }
      return false;
    });
  }

  function streamLabel(id) {
    if (id === "all") return "All Research Streams";
    var list = (state.data && state.data.streams) || [];
    for (var i = 0; i < list.length; i++) {
      if (list[i].id === id) return list[i].label;
    }
    return id;
  }

  function renderStoryRings() {
    var bar = document.getElementById("ig-stories-bar");
    bar.replaceChildren();

    WALKTHROUGH_BUBBLES.forEach(function (b) {
      var btn = el("button", "story-bubble");
      btn.type = "button";
      var ring = el("span", "story-ring");
      var img = document.createElement("img");
      img.src = safeAsset(b.img);
      img.alt = "Illustration: " + b.label;
      img.loading = "lazy";
      ring.appendChild(img);
      btn.appendChild(ring);
      btn.appendChild(el("span", "story-ring-lbl", b.label));
      btn.addEventListener("click", function () {
        openWelcomeAt(b.slide);
      });
      bar.appendChild(btn);
    });

    bar.appendChild(el("span", "stories-divider"));

    var shortNames = {
      "OPEN-WORLD-MED-10": "Paracetamol",
      "OPEN-WORLD-MED-08": "BMI & Waist",
      "OPEN-WORLD-CHEM-04": "Catalysts",
      "OPEN-WORLD-PHYS-01": "Supernovae",
      "FMM-3RUNG-LADDER": "Matrix Math",
      "GF5-45-6-EXHAUSTIVE": "Error Codes",
      "OPEN-WORLD-EARTH-03": "Earthquakes",
      "OPEN-WORLD-CLIM-09": "Climate",
      "OPEN-WORLD-BIO-02": "Animal Scale",
      "OPEN-WORLD-NET-07": "Networks",
      "AUDIT-2732-PAPERS": "Self-Audit"
    };

    state.data.records.forEach(function (r) {
      if (r.kind !== "flagship_audit") return;
      var pics = visualsForRecord(r);
      var lbl = shortNames[r.id] || r.id;
      var btn = el("button", "story-bubble");
      btn.type = "button";
      var ring = el("span", "story-ring");
      var img = document.createElement("img");
      img.src = safeAsset(pics[0]);
      img.alt = "Illustration: " + lbl;
      img.loading = "lazy";
      ring.appendChild(img);
      btn.appendChild(ring);
      btn.appendChild(el("span", "story-ring-lbl", lbl));
      btn.addEventListener("click", function () {
        openPostModal(r.id);
      });
      bar.appendChild(btn);
    });
  }

  function renderStreams() {
    var counts = { all: state.data.records.length };
    state.data.records.forEach(function (r) {
      counts[r.stream] = (counts[r.stream] || 0) + 1;
    });
    document.getElementById("total-count-lbl").textContent = counts.all.toLocaleString() + " items";

    var box = document.getElementById("stream-list");
    box.replaceChildren();

    var items = [{ id: "all", label: "All Streams" }].concat(state.data.streams);
    items.forEach(function (s) {
      var cnt = counts[s.id] || 0;
      var btn = el("button", state.stream === s.id ? "stream-row is-selected" : "stream-row");
      btn.type = "button";
      btn.setAttribute("data-stream", s.id);
      btn.appendChild(el("span", "stream-lbl", s.label));
      btn.appendChild(el("span", "stream-num", cnt.toLocaleString()));
      btn.addEventListener("click", function () {
        state.stream = s.id;
        state.limit = 48;
        if (state.telemetryOpen) toggleTelemetry(false);
        document.getElementById("feed-scroll").scrollTop = 0;
        renderStreams();
        renderFeed();
      });
      box.appendChild(btn);
    });
  }

  function renderFeed() {
    var list = filteredRecords();
    document.getElementById("center-stream-title").textContent = streamLabel(state.stream);
    document.getElementById("filtered-count-lbl").textContent = list.length.toLocaleString() + " posts";

    var grid = document.getElementById("paper-list");
    var moreWrap = document.getElementById("feed-more-wrap");
    grid.replaceChildren();
    moreWrap.replaceChildren();

    if (!list.length) {
      var empty = el("div", "", "No visual posts match this search.");
      empty.style.cssText = "padding:36px;text-align:center;color:var(--muted);grid-column:1/-1;";
      grid.appendChild(empty);
      return;
    }

    var slice = list.slice(0, state.limit);
    slice.forEach(function (r) {
      var card = el("button", "ig-feed-card");
      card.type = "button";
      card.setAttribute("data-record-id", r.id);

      var head = el("div", "ifc-head");
      head.appendChild(el("span", "ifc-stream", streamLabel(r.stream) + (r.year ? " • " + r.year : "")));
      head.appendChild(el("span", "count-mono", r.id));
      card.appendChild(head);

      var pics = visualsForRecord(r);
      var slidesCount = pics.length + ((r.story_sentences && r.story_sentences.length) ? 1 : 0);

      var pWrap = el("div", "ifc-photo-wrap");
      var img = document.createElement("img");
      img.className = "ifc-photo";
      img.src = safeAsset(pics[0]);
      img.alt = "Illustration: " + r.title;
      img.loading = "lazy";
      pWrap.appendChild(img);
      pWrap.appendChild(el("span", "ifc-slides-pill", slidesCount + " slides"));
      card.appendChild(pWrap);

      var body = el("div", "ifc-body");
      var badges = el("div", "ifc-badges");
      var revSpec = reviewBadgeSpec(r.l1_review_status || r.review_status);
      badges.appendChild(el("span", revSpec.cls, revSpec.shortText));
      badges.appendChild(el("span", "tag-chip", r.badge));
      body.appendChild(badges);

      body.appendChild(el("h3", "ifc-title", r.title));
      var previewTxt = (r.story_sentences && r.story_sentences.length)
        ? r.story_sentences[0].text
        : (r.lens_one_line || "");
      body.appendChild(el("p", "ifc-story", previewTxt));

      var cta = el("div", "ifc-cta");
      cta.appendChild(el("span", "", "Open Visual Story & Proof"));
      cta.appendChild(el("span", "", "→"));
      body.appendChild(cta);

      card.appendChild(body);
      card.addEventListener("click", function () {
        openPostModal(r.id);
      });
      grid.appendChild(card);
    });

    if (list.length > state.limit) {
      var more = el("button", "btn-more", "Load More Posts (" + (list.length - state.limit).toLocaleString() + " remaining)");
      more.type = "button";
      more.addEventListener("click", function () {
        state.limit += 48;
        renderFeed();
      });
      moreWrap.appendChild(more);
    }
  }

  function buildCarouselSlides(rec) {
    var imgs = visualsForRecord(rec);
    var slides = imgs.map(function (src) {
      return { type: "image", src: src };
    });
    if (rec.story_sentences && rec.story_sentences.length) {
      slides.push({
        type: "quote",
        kicker: streamLabel(rec.stream) + " • Plain Story Card",
        text: rec.story_sentences[0].text
      });
    }
    return slides;
  }

  function highlightEvidenceRow(refId) {
    var target = document.getElementById("ev-row-" + refId);
    if (!target) return;
    document.querySelectorAll(".ev-row").forEach(function (row) {
      row.classList.remove("is-highlighted");
    });
    target.classList.add("is-highlighted");
    target.scrollIntoView({ behavior: "smooth", block: "nearest" });
  }

  function openPostModal(recordId) {
    state.lastPostTrigger = document.activeElement;
    state.openPostId = recordId;
    state.postSlideIdx = 0;
    renderPostModal();
    var modal = document.getElementById("post-modal");
    modal.hidden = false;
    document.getElementById("post-modal-body").scrollTop = 0;
    document.getElementById("btn-close-post").focus();
  }

  function closePostModal() {
    document.getElementById("post-modal").hidden = true;
    state.openPostId = null;
    if (state.lastPostTrigger && typeof state.lastPostTrigger.focus === "function") {
      state.lastPostTrigger.focus();
    }
  }

  function stepPostPaper(delta) {
    var list = filteredRecords();
    if (!list.length) return;
    var curIdx = 0;
    for (var i = 0; i < list.length; i++) {
      if (list[i].id === state.openPostId) {
        curIdx = i;
        break;
      }
    }
    var nextIdx = curIdx + delta;
    if (nextIdx >= 0 && nextIdx < list.length) {
      state.openPostId = list[nextIdx].id;
      state.postSlideIdx = 0;
      renderPostModal();
      document.getElementById("post-modal-body").scrollTop = 0;
    }
  }

  function renderPostModal() {
    var rec = null;
    for (var i = 0; i < state.data.records.length; i++) {
      if (state.data.records[i].id === state.openPostId) {
        rec = state.data.records[i];
        break;
      }
    }
    var container = document.getElementById("post-modal-body");
    container.replaceChildren();
    if (!rec) return;

    document.getElementById("post-modal-id").textContent = rec.id + " • " + streamLabel(rec.stream);

    var l1Rev = reviewBadgeSpec(rec.l1_review_status || rec.review_status);
    var l2Rev = reviewBadgeSpec(rec.l2_review_status || rec.review_status);

    /* 1. Top Swipeable Visual Carousel */
    var slides = buildCarouselSlides(rec);
    if (state.postSlideIdx >= slides.length) state.postSlideIdx = 0;
    var cur = slides[state.postSlideIdx];

    var stage = el("div", "ig-post-stage");
    if (cur.type === "image") {
      var heroImg = document.createElement("img");
      heroImg.src = safeAsset(cur.src);
      heroImg.alt = "Illustration: " + rec.title;
      stage.appendChild(heroImg);
    } else {
      var qSlide = el("div", "ig-quote-slide");
      qSlide.appendChild(el("span", "ig-quote-kicker", cur.kicker));
      qSlide.appendChild(el("p", "ig-quote-text", cur.text));
      stage.appendChild(qSlide);
    }

    stage.appendChild(el("span", "ig-counter-pill", (state.postSlideIdx + 1) + " / " + slides.length));

    if (slides.length > 1) {
      if (state.postSlideIdx > 0) {
        var prevBtn = el("button", "ig-nav-arrow ig-nav-prev", "‹");
        prevBtn.type = "button";
        prevBtn.setAttribute("aria-label", "Previous visual slide");
        prevBtn.addEventListener("click", function () {
          state.postSlideIdx -= 1;
          renderPostModal();
        });
        stage.appendChild(prevBtn);
      }
      if (state.postSlideIdx < slides.length - 1) {
        var nextBtn = el("button", "ig-nav-arrow ig-nav-next", "›");
        nextBtn.type = "button";
        nextBtn.setAttribute("aria-label", "Next visual slide");
        nextBtn.addEventListener("click", function () {
          state.postSlideIdx += 1;
          renderPostModal();
        });
        stage.appendChild(nextBtn);
      }
    }
    container.appendChild(stage);

    var igFoot = el("div", "ig-post-foot");
    var dots = el("div", "ig-dots");
    slides.forEach(function (_s, idx) {
      var dot = el("button", idx === state.postSlideIdx ? "ig-dot is-active" : "ig-dot");
      dot.type = "button";
      dot.setAttribute("aria-label", "Slide " + (idx + 1));
      dot.addEventListener("click", function () {
        state.postSlideIdx = idx;
        renderPostModal();
      });
      dots.appendChild(dot);
    });
    igFoot.appendChild(dots);
    igFoot.appendChild(el("span", "ig-credit", "Illustrative visual • Z-Image-Turbo (Apache-2.0)"));
    container.appendChild(igFoot);

    /* 2. Story & Proof Below the Image */
    var body = el("div", "post-content-body");

    var kicker = el("div", "ifc-badges");
    kicker.appendChild(el("span", "tag-chip", rec.badge));
    kicker.appendChild(el("span", l1Rev.cls, l1Rev.longText));
    body.appendChild(kicker);

    var h1 = el("h2", "reader-title", rec.title);
    h1.id = "post-modal-heading";
    body.appendChild(h1);

    if (rec.medical_notice || rec.stream === "medicine") {
      body.appendChild(el("div", "med-safety-note", "Important Notice: " + state.data.disclaimer));
    }

    var l1 = el("section", "layer-story");
    var l1Head = el("div", "layer-head");
    l1Head.appendChild(el("h3", "", "Plain Everyday Story (Without Good/Bad Labels)"));
    l1Head.appendChild(el("span", l1Rev.cls, l1Rev.shortText));
    l1.appendChild(l1Head);

    var sList = el("div", "story-para-list");
    (rec.story_sentences || []).forEach(function (s) {
      var p = el("p", "story-line", s.text);
      if (s.ref) {
        var jump = el("button", "ev-jump", "See #" + s.ref);
        jump.type = "button";
        jump.addEventListener("click", function () {
          highlightEvidenceRow(s.ref);
        });
        p.appendChild(jump);
      }
      sList.appendChild(p);
    });
    l1.appendChild(sList);
    body.appendChild(l1);

    if (rec.metrics && rec.metrics.length) {
      var nGrid = el("section", "numbers-grid");
      rec.metrics.forEach(function (m) {
        var tile = el("div", "num-tile");
        tile.appendChild(el("span", "num-lbl", m[0]));
        tile.appendChild(el("span", "num-val", m[1]));
        nGrid.appendChild(tile);
      });
      body.appendChild(nGrid);
    }

    var l2 = el("section", "layer-evidence");
    var l2Head = el("div", "layer-head");
    l2Head.appendChild(el("h3", "", "Exact Assumptions, Perspectives & Researcher-Verifiable Evidence"));
    l2Head.appendChild(el("span", l2Rev.cls, l2Rev.shortText));
    l2.appendChild(l2Head);

    var evList = el("div", "ev-list");
    (rec.evidence_items || []).forEach(function (ev) {
      var row = el("div", "ev-row");
      row.id = "ev-row-" + ev.id;
      var top = el("div", "ev-row-top");
      top.appendChild(el("span", "ev-code", "#" + ev.id));
      top.appendChild(el("span", "ev-title", ev.label));
      row.appendChild(top);
      row.appendChild(el("p", "ev-detail", ev.detail));
      evList.appendChild(row);
    });
    l2.appendChild(evList);
    body.appendChild(l2);

    var srcBox = el("section", "sources-card");
    srcBox.appendChild(el("h4", "", "Primary Data & Source Documents"));
    var srcRow = el("div", "sources-row");
    (rec.proofs || []).forEach(function (p) {
      var a = el("a", "source-link", p[0] + " ↗");
      a.href = safeUrl(p[1]);
      a.target = "_blank";
      a.rel = "noopener";
      srcRow.appendChild(a);
    });
    srcBox.appendChild(srcRow);
    body.appendChild(srcBox);

    container.appendChild(body);
  }

  function renderTelemetry() {
    var t = state.data.telemetry || {};
    document.getElementById("gpu-pill-text").textContent =
      "4× Qwen4-35B (" + (t.combined_4gpu_effective_decode_tok_s || "—") + " tok/s) + Z-Image";

    var wrap = document.getElementById("telemetry-body");
    wrap.replaceChildren();

    var card = el("div", "telemetry-box");
    var h2 = el("h2", "", "Clover AI & Open Visual Studio Telemetry");
    h2.style.cssText = "font-family:var(--serif);margin:0 0 8px;";
    card.appendChild(h2);

    var sub = el(
      "p",
      "",
      "Aggregate execution metrics across 4× Qwen4-35B-A3B text instances (clubbed prompts + post-decode & back-translation verifier) and Tongyi-MAI/Z-Image-Turbo (Apache-2.0) visual generation."
    );
    sub.style.cssText = "color:var(--ink-2);margin:0 0 16px;";
    card.appendChild(sub);

    var grid = el("div", "numbers-grid");
    var rows = [
      ["Text Models Active", "4× Qwen4-35B-A3B"],
      ["Visual Model Used", "Z-Image-Turbo (Apache-2.0)"],
      ["Unused Extra Nodes", "0 (Kept Off)"],
      ["Club Size / Prompt", String(t.club_size_papers_per_call || 8) + " Papers"],
      ["Combined 4-GPU Decode", String(t.combined_4gpu_effective_decode_tok_s || "—") + " tok/s"],
      ["Bespoke Visuals Generated", "42 Sunlit WebP Cards"],
      ["Verified Layer-1 Stories", String(t.verified_layer1_clubbed_papers || 0)],
      ["Total Atlas Items", Number(t.total_atlas_records || 0).toLocaleString()]
    ];
    rows.forEach(function (pair) {
      var tile = el("div", "num-tile");
      tile.appendChild(el("span", "num-lbl", pair[0]));
      tile.appendChild(el("span", "num-val", pair[1]));
      grid.appendChild(tile);
    });
    card.appendChild(grid);
    wrap.appendChild(card);
  }

  function renderSlide() {
    var idx = state.slideIndex;
    document.getElementById("story-step-pill").textContent = "Story " + (idx + 1) + " of " + state.slideCount + " • Look Without Labels";

    document.querySelectorAll("[data-slide-panel]").forEach(function (panel) {
      var pIdx = Number(panel.getAttribute("data-slide-panel"));
      var active = pIdx === idx;
      panel.hidden = !active;
      if (active) {
        var imgPath = panel.getAttribute("data-img");
        var altText = panel.getAttribute("data-alt");
        var hero = document.getElementById("story-hero-img");
        if (imgPath) hero.src = safeAsset(imgPath);
        if (altText) hero.alt = altText;
      }
    });

    document.querySelectorAll(".story-seg").forEach(function (seg) {
      var sIdx = Number(seg.getAttribute("data-slide"));
      seg.classList.toggle("is-done", sIdx < idx);
      seg.classList.toggle("is-current", sIdx === idx);
    });

    document.getElementById("btn-story-prev").hidden = idx === 0;
    document.getElementById("btn-story-next").textContent =
      idx === state.slideCount - 1 ? "Explore the Visual Feed →" : "Next Story →";
  }

  function openWelcomeAt(idx) {
    state.slideIndex = idx || 0;
    renderSlide();
    var modal = document.getElementById("welcome-modal");
    modal.hidden = false;
    document.getElementById("btn-story-next").focus();
  }

  function closeWelcome() {
    var modal = document.getElementById("welcome-modal");
    modal.hidden = true;
    try {
      localStorage.setItem(WELCOME_KEY, "1");
    } catch (_e) {}
    document.getElementById("btn-open-welcome").focus();
  }

  function toggleTelemetry(forceState) {
    state.telemetryOpen = forceState !== undefined ? forceState : !state.telemetryOpen;
    document.getElementById("atlas-workspace").hidden = state.telemetryOpen;
    document.getElementById("view-telemetry").hidden = !state.telemetryOpen;
    document.getElementById("btn-toggle-telemetry").classList.toggle("is-active", state.telemetryOpen);
  }

  function bindEvents() {
    document.getElementById("btn-open-welcome").addEventListener("click", function () {
      openWelcomeAt(0);
    });
    document.getElementById("btn-close-welcome-x").addEventListener("click", closeWelcome);

    document.getElementById("btn-story-prev").addEventListener("click", function () {
      if (state.slideIndex > 0) {
        state.slideIndex -= 1;
        renderSlide();
      }
    });

    document.getElementById("btn-story-next").addEventListener("click", function () {
      if (state.slideIndex < state.slideCount - 1) {
        state.slideIndex += 1;
        renderSlide();
      } else {
        closeWelcome();
      }
    });

    document.querySelectorAll(".story-seg").forEach(function (seg) {
      seg.addEventListener("click", function () {
        state.slideIndex = Number(seg.getAttribute("data-slide"));
        renderSlide();
      });
    });

    document.getElementById("welcome-modal").addEventListener("click", function (e) {
      if (e.target.id === "welcome-modal") closeWelcome();
    });

    document.getElementById("btn-close-post").addEventListener("click", closePostModal);
    document.getElementById("btn-prev-paper").addEventListener("click", function () {
      stepPostPaper(-1);
    });
    document.getElementById("btn-next-paper").addEventListener("click", function () {
      stepPostPaper(1);
    });
    document.getElementById("post-modal").addEventListener("click", function (e) {
      if (e.target.id === "post-modal") closePostModal();
    });

    document.addEventListener("keydown", function (e) {
      if (!document.getElementById("welcome-modal").hidden) {
        if (e.key === "Escape") {
          closeWelcome();
        } else if (e.key === "ArrowRight" && state.slideIndex < state.slideCount - 1) {
          state.slideIndex += 1;
          renderSlide();
        } else if (e.key === "ArrowLeft" && state.slideIndex > 0) {
          state.slideIndex -= 1;
          renderSlide();
        }
        return;
      }
      if (!document.getElementById("post-modal").hidden) {
        if (e.key === "Escape") {
          closePostModal();
        }
      }
    });

    document.getElementById("btn-toggle-telemetry").addEventListener("click", function () {
      toggleTelemetry();
    });

    document.getElementById("paper-search").addEventListener("input", function (e) {
      state.query = e.target.value;
      state.limit = 48;
      renderFeed();
    });

    document.querySelectorAll(".pill-btn").forEach(function (btn) {
      btn.addEventListener("click", function () {
        state.kind = btn.getAttribute("data-kind");
        state.limit = 48;
        document.querySelectorAll(".pill-btn").forEach(function (b) {
          b.classList.toggle("is-active", b === btn);
        });
        document.getElementById("feed-scroll").scrollTop = 0;
        renderFeed();
      });
    });
  }

  function boot(payload) {
    state.data = payload;
    bindEvents();
    renderStoryRings();
    renderStreams();
    renderFeed();
    renderTelemetry();

    var seen = false;
    try {
      seen = localStorage.getItem(WELCOME_KEY) === "1";
    } catch (_e) {}
    if (!seen) {
      openWelcomeAt(0);
    }
  }

  if (window.ATLAS_SNAPSHOT) {
    boot(window.ATLAS_SNAPSHOT);
  } else {
    fetch("data/atlas_snapshot.json")
      .then(function (r) { return r.json(); })
      .then(boot);
  }
})();
