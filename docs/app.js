(function () {
  "use strict";

  var WELCOME_KEY = "clover_atlas_pure_story_seen_v3";

  var STREAM_LABELS = {
    "all": "All Topics",
    "medicine": "Health & Medicine",
    "biology-genetics": "Nature & Biology",
    "chemistry": "Energy & Chemistry",
    "physics": "Space & Physics",
    "earth-climate": "Earth & Climate",
    "neuroscience": "Brain & Mind",
    "mathematics": "Patterns & Math",
    "computer-science": "Computing & Networks",
    "ai-solved-science": "AI & Discovery",
    "materials": "Materials & Matter",
    "engineering": "Machines & Engineering",
    "economics": "People & Markets"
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

  var state = {
    data: null,
    stream: "all",
    kind: "all",
    query: "",
    limit: 36,
    deck: [],
    deckIndex: 0,
    deckMode: "top_stories",
    lastTrigger: null
  };

  function el(tag, cls, text) {
    var node = document.createElement(tag);
    if (cls) node.className = cls;
    if (text !== undefined && text !== null) node.textContent = String(text);
    return node;
  }

  var ASSET_BASE = "";
  if (typeof window.CLOVER_ATLAS_BASE === "string" && /^https:\/\/[A-Za-z0-9_.:/-]+$/.test(window.CLOVER_ATLAS_BASE)) {
    ASSET_BASE = window.CLOVER_ATLAS_BASE.replace(/\/?$/, "/");
  }

  function safeUrl(u) {
    var s = String(u || "");
    if (s.indexOf("https://") === 0) return s;
    return "#";
  }

  function safeAsset(p) {
    var s = String(p || "");
    if (/^assets\/[A-Za-z0-9_./-]+$/.test(s) && s.indexOf("..") === -1) {
      return ASSET_BASE ? (ASSET_BASE + s) : s;
    }
    if (s.indexOf("https://") === 0) return s;
    return ASSET_BASE ? (ASSET_BASE + "assets/robo_clover.png") : "assets/robo_clover.png";
  }

  function streamLabel(id) {
    return STREAM_LABELS[id] || id;
  }

  function visualsForRecord(r) {
    if (r.visual_slides && r.visual_slides.length) return r.visual_slides;
    if (FLAGSHIP_VISUALS[r.id]) return FLAGSHIP_VISUALS[r.id];
    var low = (r.human_title || r.title || "").toLowerCase();
    if (low.indexOf("protein") !== -1 || low.indexOf("enzyme") !== -1 || low.indexOf("cell") !== -1) {
      return ["assets/visuals/topic_protein.webp", STREAM_VISUALS[r.stream] || "assets/visuals/topic_biology.webp"];
    }
    if (low.indexOf("light") !== -1 || low.indexOf("optic") !== -1 || low.indexOf("laser") !== -1 || low.indexOf("photon") !== -1) {
      return ["assets/visuals/topic_optics.webp", STREAM_VISUALS[r.stream] || "assets/visuals/topic_physics.webp"];
    }
    return [STREAM_VISUALS[r.stream] || "assets/visuals/story_5_clover_atlas.webp", "assets/visuals/story_5_clover_atlas.webp"];
  }

  function plainCheckNote(rec) {
    if (rec.kind === "flagship_audit") {
      return "Checked by two reviewers • Verify the original proof:";
    }
    if (rec.mode === "abstract_verified_llm" || rec.mode === "abstract_direct_clean") {
      return "Summarized from the published abstract, automatically checked • Study & guide:";
    }
    return "Summarized from the study's recorded method & boundaries • Study & guide:";
  }

  function withMedSub(rec, subText, isLast) {
    var base = String(subText || "");
    if (!isLast) return base;
    if (rec.stream === "medicine" || rec.medical_notice) {
      if (base.toLowerCase().indexOf("doctor or pharmacist") === -1) {
        var medLine = "Shared for everyday understanding. Always talk with a doctor or pharmacist before changing any medicine.";
        return base ? (base + " " + medLine) : medLine;
      }
    }
    return base;
  }

  function buildPostWalkthroughDeck(rec) {
    var pics = visualsForRecord(rec);
    var stName = streamLabel(rec.stream);
    var pNote = plainCheckNote(rec);
    if (rec.walkthrough_slides && rec.walkthrough_slides.length) {
      return rec.walkthrough_slides.map(function (sl, idx) {
        var isLast = idx === rec.walkthrough_slides.length - 1;
        return {
          kicker: stName,
          stepLabel: "Card " + (idx + 1) + " of " + rec.walkthrough_slides.length,
          img: sl.img || pics[idx % pics.length],
          alt: "Illustration: " + (rec.human_title || rec.title),
          heading: sl.heading,
          body: sl.body,
          sub: withMedSub(rec, sl.sub, isLast),
          proofNote: isLast ? pNote : "",
          proofs: isLast ? (rec.proofs || []) : []
        };
      });
    }

    var sents = rec.story_sentences || [];
    var slides = [];
    var p0 = pics[0];
    var p1 = pics[1 % pics.length];

    if (sents.length >= 2) {
      slides.push({
        kicker: stName,
        img: p0,
        alt: "Illustration: " + (rec.human_title || rec.title),
        heading: rec.human_title || rec.title,
        body: sents[0].text,
        sub: "Tap Next to see what changes when the setting shifts.",
        proofNote: "",
        proofs: []
      });
      for (var i = 1; i < sents.length; i++) {
        var last = i === sents.length - 1;
        slides.push({
          kicker: stName,
          img: i % 2 === 1 ? p1 : p0,
          alt: "Illustration: " + (rec.human_title || rec.title),
          heading: last ? "Looking Without a Single Label" : "The Wider Picture",
          body: sents[i].text,
          sub: withMedSub(rec, "", last),
          proofNote: last ? pNote : "",
          proofs: last ? (rec.proofs || []) : []
        });
      }
    } else {
      slides.push({
        kicker: stName,
        img: p0,
        alt: "Illustration: " + (rec.human_title || rec.title),
        heading: rec.human_title || rec.title,
        body: (sents[0] && sents[0].text) || rec.lens_one_line || "",
        sub: withMedSub(rec, "", true),
        proofNote: pNote,
        proofs: rec.proofs || []
      });
    }

    slides.forEach(function (s, idx) {
      s.stepLabel = "Card " + (idx + 1) + " of " + slides.length;
    });
    return slides;
  }

  function recordPriority(r) {
    if (r.kind === "flagship_audit") return 0;
    if (r.walkthrough_slides && r.walkthrough_slides.length) return 1;
    if (r.turtle_plain) return 2;
    if (r.kind === "field_tension") return 3;
    return 4;
  }

  function filteredRecords() {
    if (!state.data) return [];
    var q = state.query.trim().toLowerCase();
    var matches = state.data.records.filter(function (r) {
      if (state.stream !== "all" && r.stream !== state.stream) return false;
      if (state.kind === "curated") {
        if (r.kind !== "flagship_audit" && !r.turtle_plain && !r.walkthrough_slides) return false;
      }
      if (!q) return true;
      var ht = (r.human_title || r.title || "").toLowerCase();
      var hk = (r.feed_hook || r.lens_one_line || "").toLowerCase();
      if (ht.indexOf(q) !== -1 || hk.indexOf(q) !== -1) return true;
      var ws = r.walkthrough_slides || [];
      for (var k = 0; k < ws.length; k++) {
        if ((ws[k].body || "").toLowerCase().indexOf(q) !== -1) return true;
      }
      var sents = r.story_sentences || [];
      for (var i = 0; i < sents.length; i++) {
        if ((sents[i].text || "").toLowerCase().indexOf(q) !== -1) return true;
      }
      return false;
    });
    return matches.slice().sort(function (a, b) {
      return recordPriority(a) - recordPriority(b);
    });
  }

  function renderTopTruthRow() {
    var bar = document.getElementById("ig-stories-bar");
    bar.replaceChildren();
    var stories = (state.data && state.data.top_stories) || [];
    stories.forEach(function (st, idx) {
      var btn = el("button", "story-bubble");
      btn.type = "button";
      var ring = el("span", "story-ring");
      var img = document.createElement("img");
      img.src = safeAsset(st.img);
      img.alt = st.alt || ("Illustration: " + st.ring_label);
      ring.appendChild(img);
      btn.appendChild(ring);
      btn.appendChild(el("span", "story-ring-lbl", st.ring_label));
      btn.addEventListener("click", function () {
        openTopStoriesAt(idx, btn);
      });
      bar.appendChild(btn);
    });
  }

  function renderStreams() {
    var pool = state.kind === "curated"
      ? state.data.records.filter(function (r) { return r.kind === "flagship_audit" || r.turtle_plain || r.walkthrough_slides; })
      : state.data.records;

    var counts = { all: pool.length };
    pool.forEach(function (r) {
      counts[r.stream] = (counts[r.stream] || 0) + 1;
    });
    document.getElementById("total-count-lbl").textContent = counts.all.toLocaleString() + " stories";

    var box = document.getElementById("stream-list");
    box.replaceChildren();

    var items = [{ id: "all" }].concat(state.data.streams);
    items.forEach(function (s) {
      var cnt = counts[s.id] || 0;
      var btn = el("button", state.stream === s.id ? "stream-row is-selected" : "stream-row");
      btn.type = "button";
      btn.appendChild(el("span", "stream-lbl", streamLabel(s.id)));
      btn.appendChild(el("span", "stream-num", cnt.toLocaleString()));
      btn.addEventListener("click", function () {
        state.stream = s.id;
        state.limit = 36;
        setMobileStreamsOpen(false);
        if (window.scrollY > 180) {
          window.scrollTo({ top: 0, behavior: "smooth" });
        }
        renderStreams();
        renderFeed();
      });
      box.appendChild(btn);
    });

    var mobBtn = document.getElementById("btn-mobile-topics");
    if (mobBtn) {
      mobBtn.textContent = streamLabel(state.stream) + " ▾";
    }
  }

  function renderFeed() {
    var list = filteredRecords();
    var col = document.getElementById("paper-list");
    var moreWrap = document.getElementById("feed-more-wrap");
    col.replaceChildren();
    moreWrap.replaceChildren();

    if (!list.length) {
      var empty = el("div", "", "No stories match that search yet — try switching to All Stories.");
      empty.style.cssText = "padding:40px 20px;text-align:center;color:var(--muted);";
      col.appendChild(empty);
      return;
    }

    list.slice(0, state.limit).forEach(function (r, postIdx) {
      var deck = buildPostWalkthroughDeck(r);
      var pics = visualsForRecord(r);

      var post = el("button", "ig-post");
      post.type = "button";

      /* Instagram Post Header */
      var head = el("div", "ig-post-header");
      var av = document.createElement("img");
      av.className = "ig-avatar";
      av.src = safeAsset(STREAM_VISUALS[r.stream] || pics[0]);
      av.alt = "Illustration: " + streamLabel(r.stream);
      if (postIdx >= 4) av.loading = "lazy";
      head.appendChild(av);

      var aWrap = el("div", "ig-author-wrap");
      aWrap.appendChild(el("span", "ig-author-name", streamLabel(r.stream)));
      aWrap.appendChild(el("span", "ig-author-sub", "Look Without Good or Bad Labels"));
      head.appendChild(aWrap);

      head.appendChild(el("span", "ig-steps-pill", deck.length + "-card story"));
      post.appendChild(head);

      /* Full-Width Crisp Sunlit Photo */
      var pFrame = el("div", "ig-photo-frame");
      var hero = document.createElement("img");
      hero.src = safeAsset(pics[0]);
      hero.alt = "Illustration: " + (r.human_title || r.title);
      if (postIdx >= 4) hero.loading = "lazy";
      pFrame.appendChild(hero);
      post.appendChild(pFrame);

      /* Instagram Action Row (Slide Dots + Open Story Cue) */
      var act = el("div", "ig-action-bar");
      var dots = el("div", "ig-dots-preview");
      for (var d = 0; d < deck.length; d++) {
        dots.appendChild(el("span", d === 0 ? "ig-dot-mini is-first" : "ig-dot-mini"));
      }
      act.appendChild(dots);
      act.appendChild(el("span", "ig-open-hint", "Read story →"));
      post.appendChild(act);

      /* Human Summary Headline + Exact Original Paper Title + Hook */
      var cap = el("div", "ig-caption-box");
      var mainHead = r.plain_subtitle || r.human_title || r.title;
      cap.appendChild(el("h3", "ig-post-title", mainHead));
      if (r.plain_subtitle && r.title && r.plain_subtitle !== r.title) {
        cap.appendChild(el("div", "ig-real-paper-title", "Paper: " + r.title));
      }
      var hook = r.feed_hook
        || (r.walkthrough_slides && r.walkthrough_slides[0] && r.walkthrough_slides[0].body)
        || (r.story_sentences && r.story_sentences[0] && r.story_sentences[0].text)
        || r.lens_one_line
        || "";
      cap.appendChild(el("p", "ig-post-hook", hook));
      post.appendChild(cap);

      post.addEventListener("click", function () {
        openRecordModal(r, post);
      });
      col.appendChild(post);
    });

    if (list.length > state.limit) {
      var more = el("button", "btn-more", "Show More Stories (" + (list.length - state.limit).toLocaleString() + " more)");
      more.type = "button";
      more.addEventListener("click", function () {
        state.limit += 36;
        renderFeed();
      });
      moreWrap.appendChild(more);
    }
  }

  function openRecordModal(rec, triggerEl) {
    var deck = buildPostWalkthroughDeck(rec);
    openDeck(deck, 0, "post", triggerEl);
    if (window.history && window.history.replaceState) {
      try {
        var u = new URL(window.location.href);
        u.searchParams.set("story", rec.id);
        window.history.replaceState(null, "", u.pathname + u.search + u.hash);
      } catch (_e) {}
    }
  }

  function openTopStoriesAt(idx, triggerEl) {
    var raw = (state.data && state.data.top_stories) || [];
    var deck = raw.map(function (st, i) {
      return {
        kicker: "Neither Good Nor Bad • Everyday Example",
        stepLabel: "Example " + (i + 1) + " of " + raw.length,
        img: st.img,
        alt: st.alt || ("Illustration: " + st.title),
        heading: st.title,
        body: st.body,
        sub: st.sub || "",
        proofNote: "Learn more from an open reference:",
        proofs: st.proofs || []
      };
    });
    openDeck(deck, idx || 0, "top_stories", triggerEl || document.getElementById("btn-open-welcome"));
  }

  function openDeck(deck, idx, mode, triggerEl) {
    if (!deck || !deck.length) return;
    state.lastTrigger = triggerEl || document.activeElement;
    state.deck = deck;
    state.deckIndex = idx || 0;
    state.deckMode = mode || "post";
    renderWalkthroughSlide();
    document.getElementById("walkthrough-modal").hidden = false;
    document.getElementById("btn-wt-next").focus();
  }

  function closeWalkthrough() {
    document.getElementById("walkthrough-modal").hidden = true;
    if (window.history && window.history.replaceState) {
      try {
        var u = new URL(window.location.href);
        if (u.searchParams.has("story")) {
          u.searchParams.delete("story");
          window.history.replaceState(null, "", u.pathname + u.search + u.hash);
        }
      } catch (_e) {}
    }
    if (state.lastTrigger && typeof state.lastTrigger.focus === "function") {
      state.lastTrigger.focus();
    }
  }

  function renderWalkthroughSlide() {
    var slide = state.deck[state.deckIndex];
    if (!slide) return;

    var img = document.getElementById("wt-img");
    img.src = safeAsset(slide.img);
    img.alt = slide.alt || ("Illustration: " + slide.heading);

    var prog = document.getElementById("wt-progress");
    prog.replaceChildren();
    state.deck.forEach(function (_s, i) {
      var seg = el("button", "story-seg");
      seg.type = "button";
      seg.classList.toggle("is-done", i < state.deckIndex);
      seg.classList.toggle("is-current", i === state.deckIndex);
      seg.setAttribute("aria-label", "Step " + (i + 1));
      seg.addEventListener("click", function () {
        state.deckIndex = i;
        renderWalkthroughSlide();
      });
      prog.appendChild(seg);
    });

    document.getElementById("wt-step-pill").textContent = slide.stepLabel;
    document.getElementById("wt-kicker").textContent = slide.kicker;
    document.getElementById("wt-heading").textContent = slide.heading;
    document.getElementById("wt-body").textContent = slide.body;
    document.getElementById("wt-sub").textContent = slide.sub || "";
    document.getElementById("wt-sub").hidden = !slide.sub;

    var pBox = document.getElementById("wt-proof-box");
    var pLbl = pBox.querySelector(".wt-proof-label");
    var pLinks = document.getElementById("wt-proof-links");
    pLinks.replaceChildren();
    if (slide.proofs && slide.proofs.length) {
      if (pLbl) pLbl.textContent = slide.proofNote || "Verify the original proof yourself:";
      var chosen = slide.proofs.length <= 3
        ? slide.proofs
        : [slide.proofs[0], slide.proofs[1], slide.proofs[slide.proofs.length - 1]];
      chosen.forEach(function (pr) {
        var a = el("a", "source-link", pr[0] + " ↗");
        a.href = safeUrl(pr[1]);
        a.target = "_blank";
        a.rel = "noopener";
        pLinks.appendChild(a);
      });
      pBox.hidden = false;
    } else {
      pBox.hidden = true;
    }

    var isLast = state.deckIndex === state.deck.length - 1;
    document.getElementById("btn-wt-prev").hidden = state.deckIndex === 0;
    document.getElementById("btn-wt-next").textContent = isLast ? "Done ✓" : "Next →";
  }

  function setMobileStreamsOpen(open) {
    var sec = document.querySelector(".sec-streams");
    var bd = document.getElementById("streams-backdrop");
    if (sec) sec.classList.toggle("is-open", !!open);
    if (bd) bd.classList.toggle("is-open", !!open);
  }

  function syncStoryArrows() {
    var bar = document.getElementById("ig-stories-bar");
    var prev = document.getElementById("btn-stories-prev");
    var next = document.getElementById("btn-stories-next");
    if (!bar || !prev || !next) return;
    prev.hidden = bar.scrollLeft <= 6;
    next.hidden = bar.scrollLeft + bar.clientWidth >= bar.scrollWidth - 6;
  }

  function bindEvents() {
    var welcomeBtn = document.getElementById("btn-open-welcome");
    if (welcomeBtn) {
      welcomeBtn.addEventListener("click", function (e) {
        openTopStoriesAt(0, e.currentTarget);
      });
    }

    var sBar = document.getElementById("ig-stories-bar");
    var sPrev = document.getElementById("btn-stories-prev");
    var sNext = document.getElementById("btn-stories-next");
    if (sBar && sPrev && sNext) {
      sPrev.addEventListener("click", function () {
        sBar.scrollBy({ left: -320, behavior: "smooth" });
      });
      sNext.addEventListener("click", function () {
        sBar.scrollBy({ left: 320, behavior: "smooth" });
      });
      sBar.addEventListener("scroll", syncStoryArrows, { passive: true });
      window.addEventListener("resize", syncStoryArrows);
    }

    var mobBtn = document.getElementById("btn-mobile-topics");
    var mobClose = document.getElementById("btn-close-streams");
    var mobBd = document.getElementById("streams-backdrop");
    if (mobBtn) {
      mobBtn.addEventListener("click", function () {
        setMobileStreamsOpen(true);
      });
    }
    if (mobClose) {
      mobClose.addEventListener("click", function () {
        setMobileStreamsOpen(false);
      });
    }
    if (mobBd) {
      mobBd.addEventListener("click", function () {
        setMobileStreamsOpen(false);
      });
    }

    document.getElementById("btn-wt-close").addEventListener("click", closeWalkthrough);

    document.getElementById("btn-wt-prev").addEventListener("click", function () {
      if (state.deckIndex > 0) {
        state.deckIndex -= 1;
        renderWalkthroughSlide();
      }
    });

    document.getElementById("btn-wt-next").addEventListener("click", function () {
      if (state.deckIndex < state.deck.length - 1) {
        state.deckIndex += 1;
        renderWalkthroughSlide();
      } else {
        closeWalkthrough();
      }
    });

    document.getElementById("walkthrough-modal").addEventListener("click", function (e) {
      if (e.target.id === "walkthrough-modal") closeWalkthrough();
    });

    document.addEventListener("keydown", function (e) {
      if (document.getElementById("walkthrough-modal").hidden) return;
      if (e.key === "Escape") {
        closeWalkthrough();
      } else if (e.key === "ArrowRight" && state.deckIndex < state.deck.length - 1) {
        state.deckIndex += 1;
        renderWalkthroughSlide();
      } else if (e.key === "ArrowLeft" && state.deckIndex > 0) {
        state.deckIndex -= 1;
        renderWalkthroughSlide();
      }
    });

    document.getElementById("paper-search").addEventListener("input", function (e) {
      state.query = e.target.value;
      state.limit = 36;
      renderFeed();
    });

    document.querySelectorAll(".pill-btn").forEach(function (btn) {
      btn.addEventListener("click", function () {
        state.kind = btn.getAttribute("data-kind");
        state.limit = 36;
        document.querySelectorAll(".pill-btn").forEach(function (b) {
          b.classList.toggle("is-active", b === btn);
        });
        if (window.scrollY > 180) {
          window.scrollTo({ top: 0, behavior: "smooth" });
        }
        renderStreams();
        renderFeed();
      });
    });
  }

  function boot(payload) {
    state.data = payload;
    bindEvents();
    renderTopTruthRow();
    renderStreams();
    renderFeed();
    window.requestAnimationFrame(syncStoryArrows);

    /* Open specific story ONLY when explicitly linked via ?story=<ID> (never auto-open on normal visits) */
    try {
      var params = new URLSearchParams(window.location.search || "");
      var targetId = params.get("story");
      if (targetId && payload.records) {
        for (var i = 0; i < payload.records.length; i++) {
          if (payload.records[i].id === targetId) {
            openRecordModal(payload.records[i], null);
            break;
          }
        }
      }
    } catch (_e) {}
  }

  if (window.ATLAS_SNAPSHOT) {
    boot(window.ATLAS_SNAPSHOT);
  } else {
    fetch((ASSET_BASE || "") + "data/atlas_snapshot.json")
      .then(function (r) { return r.json(); })
      .then(boot);
  }
})();
