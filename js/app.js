/* ============================================================
   PYQ Lab — router and renderer (classic script, offline-safe)
   ============================================================ */

(function () {
  "use strict";

  var SUBJECTS = {
    physics: {
      key: "physics",
      base: "",
      globalName: "PYQLAB_DATA",
      title: "PYQ Lab · Kerala +1 Physics",
      brandSub: "Kerala +1 Physics",
      eyebrow: "Kerala State Board · +1 Physics",
      heroTitleHtml: "Master +1 Physics through <em>previous-year papers.</em>",
      heroLede:
        "Chapter-wise Kerala +1 Physics previous-year questions: Chapters 1–10 cover an all-years PYQ bank (2009–2026) " +
        "grouped by exam year and split by sub-part, while Chapters 11–14 keep a curated six-paper selection (2018, 2019, 2020, 2022, 2023, 2025); individual cards carry printed exam tags, mostly 2021–2025, and some are undated. " +
        "Attempt each question on paper, then reveal the model answer and board tip.",
      topicStatLabel: "syllabus topics",
      cardTopicUnit: "topic",
      heroNotes: [
        {
          title: "Hybrid bank (Ch 1–10 vs Ch 11–14)",
          body: "Chapters 1–10 (Units and Measurements through Thermal Properties of Matter) form an all-years PYQ bank (2009–2026). Chapters 11–14 remain a curated six-paper selection (2018, 2019, 2020, 2022, 2023, 2025); card exam tags are printed values, mostly 2021–2025, some undated."
        },
        {
          title: "Answer keys & marks",
          body: "Marks appear as printed (or “Marks unprinted”). Solutions follow published HSSLive compilations and answer keys; any uncovered paper or part carries a PYQ Lab-authored solution badged on each card."
        }
      ],
      searchPlaceholder: "Search a topic, formula or keyword — e.g. banked road, Carnot, significant figures",
      searchLede: "Filter by chapter, printed marks, or exam year.",
      searchYearLabel: "Exam year",
      searchMarks: ["1", "1.5", "2", "2.5", "3", "4", "5"],
      chaptersSub: function (n) { return "NCERT Class XI · " + n + " chapters (Ch 1–10 all-years PYQs · Ch 11–14 curated set)"; },
      sheetSubPrefix: "Kerala State Board · +1 Physics",
      sheetFooter: "Questions and solutions adapted from HSSLIVE Kerala +1 Physics resources · personal study use",
      footerCreditHtml:
        "Questions and solutions adapted from HSSLIVE&rsquo;s Kerala +1 Physics resources " +
        "(compiled by Aneesh G, Kamil Katil Veetil, APT Kozhikode / SUMITH P, HSPTA Malappuram, Saju K. John, and Muhammed Siyad MP). " +
        "For personal study use. Not affiliated with HSSLIVE.",
      examEnabled: true,
      hasTopicTable: false,
      dataFile: "data/questlab-data.js"
    },
    maths: {
      key: "maths",
      base: "maths",
      globalName: "PYQLAB_MATHS",
      title: "PYQ Lab · Kerala +1 Mathematics",
      brandSub: "Kerala +1 Mathematics",
      eyebrow: "Kerala State Board · +1 Mathematics",
      heroTitleHtml: "Master +1 Maths through <em>previous-year papers.</em>",
      heroLede:
        "Chapter-wise Kerala +1 Mathematics questions from 2008–2026 board papers, grouped by exam year and tagged by syllabus topic. Attempt each question on paper, then reveal the step-by-step solution and tip.",
      topicStatLabel: "syllabus topics",
      cardTopicUnit: "topic",
      heroNotes: [
        {
          title: "How to use this",
          body: "Pick a chapter, work through the questions grouped by exam year with pen and paper, then reveal the steps and final answer."
        },
        {
          title: "Answer keys & provenance",
          body: "Solutions follow the HSSLive answer keys where published; chapters and years without a published key carry PYQ Lab-authored solutions clearly badged on each card."
        }
      ],
      searchPlaceholder: "Search a topic, formula or keyword — e.g. domain, De Moivre, parabola, derivative",
      searchLede: "Filter by chapter, printed marks, or exam year.",
      searchYearLabel: "Exam year",
      searchMarks: ["1", "2", "3", "4"],
      chaptersSub: function (n) { return "NCERT Class XI · " + n + " chapters"; },
      sheetSubPrefix: "Kerala State Board · +1 Mathematics",
      sheetFooter: "Questions and solutions adapted from HSSLIVE Kerala +1 Mathematics resources (Remesh Chennessery) · personal study use",
      footerCreditHtml:
        "Questions and solutions adapted from HSSLIVE&rsquo;s Kerala +1 Mathematics previous-year question bank and answer keys " +
        "(prepared by Remesh Chennessery). For personal study use. Not affiliated with HSSLIVE.",
      examEnabled: false,
      hasTopicTable: false,
      dataFile: "data/maths-data.js"
    },
    chem: {
      key: "chem",
      base: "chem",
      globalName: "PYQLAB_CHEM",
      title: "PYQ Lab · Kerala +1 Chemistry",
      brandSub: "Kerala +1 Chemistry",
      eyebrow: "Kerala State Board · +1 Chemistry",
      heroTitleHtml: "Master +1 Chemistry through <em>previous-year papers.</em>",
      heroLede:
        "Chapter-wise Kerala +1 Chemistry questions from 2008–2025 board papers covering units 1–7 " +
        "(Some Basic Concepts of Chemistry through Redox Reactions), grouped by exam year and tagged by syllabus topic. " +
        "The organic chemistry units are not covered in this bank.",
      topicStatLabel: "syllabus topics",
      cardTopicUnit: "topic",
      heroNotes: [
        {
          title: "Scope (units 1–7 only)",
          body: "Covers NCERT/SCERT Class XI units 1–7 (Some Basic Concepts of Chemistry through Redox Reactions). The remaining organic chemistry units are not covered."
        },
        {
          title: "Answer keys & provenance",
          body: "Solutions follow the published HSSLive answer keys prepared by Anil Kumar K L (PHSS Vandiperiyar, Idukki), with numericals verified independently; any part without a printed key carries a PYQ Lab-authored solution badged on each card."
        }
      ],
      searchPlaceholder: "Search a topic, formula or keyword — e.g. mole, H2O, hybridisation, ΔG°, redox",
      searchLede: "Filter by chapter, printed marks, or exam year.",
      searchYearLabel: "Exam year",
      searchMarks: ["1", "1.5", "2", "2.5", "3", "4"],
      chaptersSub: function (n) { return "NCERT Class XI · Units 1–" + n + " (through Redox Reactions)"; },
      sheetSubPrefix: "Kerala State Board · +1 Chemistry",
      sheetFooter: "Questions and solutions adapted from HSSLIVE Kerala +1 Chemistry resources (Anil Kumar K L, PHSS Vandiperiyar, Idukki) · personal study use",
      footerCreditHtml:
        "Questions and solutions adapted from HSSLIVE&rsquo;s Kerala +1 Chemistry previous-year question bank and answer keys " +
        "(prepared by Anil Kumar K L, PHSS Vandiperiyar, Idukki). For personal study use. Not affiliated with HSSLIVE.",
      examEnabled: true,
      hasTopicTable: false,
      dataFile: "data/chem-data.js"
    }
  };

  var SUBJECT = SUBJECTS.physics;
  var BASE = SUBJECT.base;
  var DATA = window.PYQLAB_DATA || null;
  var main = document.getElementById("main");
  var flat = [];
  var activeSubjectKey = null;
  var searchFocusPending = false;

  var FREQ_LABEL = {
    HIGH: "High frequency",
    MEDIUM: "Medium frequency",
    SINGLE: "Single appearance",
    NUMERICAL: "Numerical"
  };
  var FREQ_CLASS = {
    HIGH: "freq-high",
    MEDIUM: "freq-medium",
    SINGLE: "freq-single",
    NUMERICAL: "freq-numerical"
  };

  /* ---------------- utilities ---------------- */

  function esc(value) {
    return String(value == null ? "" : value)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function yearsLabel(years) {
    if (!years || !years.length) return "";
    return years.join(", ");
  }

  function plural(n, word) {
    return n + " " + word + (n === 1 ? "" : "s");
  }

  function getChapter(number) {
    if (!DATA) return null;
    for (var i = 0; i < DATA.chapters.length; i++) {
      if (DATA.chapters[i].number === Number(number)) return DATA.chapters[i];
    }
    return null;
  }

  function getQuestion(id) {
    for (var i = 0; i < flat.length; i++) {
      if (flat[i].id === id) return flat[i];
      if (flat[i].aliases && flat[i].aliases.indexOf(id) !== -1) return flat[i];
    }
    return null;
  }

  function href(path) {
    var clean = String(path || "").replace(/^\/+/, "");
    if (!BASE) return "#/" + clean;
    return "#/" + BASE + (clean ? "/" + clean : "");
  }

  function chapterHref(number) { return href("chapter/" + number); }

  function syncChrome() {
    var brand = document.querySelector(".brand");
    if (brand) brand.setAttribute("href", href(""));
    var brandSub = document.querySelector(".brand-sub");
    if (brandSub) brandSub.textContent = SUBJECT.brandSub;

    Array.prototype.forEach.call(document.querySelectorAll(".subject-switch a[data-subject]"), function (link) {
      if (link.getAttribute("data-subject") === SUBJECT.key) {
        link.setAttribute("aria-current", "page");
      } else {
        link.removeAttribute("aria-current");
      }
    });

    var navChapters = document.querySelector('.site-nav a[data-nav="chapters"]');
    if (navChapters) navChapters.setAttribute("href", href(""));
    var navExam = document.querySelector('.site-nav a[data-nav="exam"]');
    if (navExam) {
      navExam.setAttribute("href", href("exam"));
      navExam.hidden = !SUBJECT.examEnabled;
      navExam.style.display = SUBJECT.examEnabled ? "" : "none";
    }
    var navAbout = document.querySelector('.site-nav a[data-nav="about"]');
    if (navAbout) navAbout.setAttribute("href", href("about"));

    var footerCredit = document.querySelector(".footer-credit");
    if (footerCredit) footerCredit.innerHTML = SUBJECT.footerCreditHtml;
    var footerNote = document.querySelector(".footer-note");
    if (footerNote) {
      footerNote.innerHTML = 'PYQ Lab &middot; offline &middot; <a href="' + href("about") + '">Sources &amp; corrections</a>';
    }
  }

  function setSubject(key) {
    var next = SUBJECTS[key] || SUBJECTS.physics;
    SUBJECT = next;
    BASE = next.base;
    DATA = window[next.globalName] || null;
    if (activeSubjectKey !== next.key) {
      activeSubjectKey = next.key;
      buildFlat();
    }
    syncChrome();
  }

  function buildFlat() {
    flat = [];
    if (!DATA) return;
    DATA.chapters.forEach(function (ch) {
      ch.questions.forEach(function (q) {
        flat.push(Object.assign({}, q, {
          chapterNumber: ch.number,
          chapterTitle: ch.title
        }));
      });
    });
  }

  function freqBadge(freq) {
    var key = String(freq || "").toUpperCase();
    var cls = FREQ_CLASS[key] || "freq-single";
    var label = FREQ_LABEL[key] || "Repeated";
    return '<span class="freq ' + cls + '">' + esc(label) + "</span>";
  }

  function parseHash() {
    var raw = location.hash.replace(/^#\/?/, "");
    var parts = raw.split("?");
    var segs = parts[0].split("/").filter(Boolean);
    var params = new URLSearchParams(parts[1] || "");
    return { segs: segs, params: params };
  }

  function navigate(hash) {
    if (location.hash === hash) {
      route();
    } else {
      location.hash = hash;
    }
  }

  function setTitle(sub) {
    document.title = sub
      ? sub + " · PYQ Lab"
      : SUBJECT.title;
  }

  /* ---------------- shared render helpers ---------------- */

  function icon(name) {
    var paths = {
      eye: '<path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12Z"></path><circle cx="12" cy="12" r="3"></circle>',
      print: '<path d="M6 9V2h12v7"></path><path d="M6 18H4a2 2 0 0 1-2-2v-5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v5a2 2 0 0 1-2 2h-2"></path><path d="M6 14h12v8H6z"></path>',
      back: '<path d="m15 18-6-6 6-6"></path>',
      chev: '<path d="m6 9 6 6 6-6"></path>',
      shuffle: '<path d="M16 3h5v5"></path><path d="M4 20 21 3"></path><path d="M21 16v5h-5"></path><path d="m15 15 6 6"></path><path d="m4 4 5 5"></path>',
      clock: '<circle cx="12" cy="12" r="9"></circle><path d="M12 7v5l3 3"></path>',
      search: '<circle cx="11" cy="11" r="7"></circle><path d="m16.5 16.5 4 4"></path>'
    };
    return '<svg viewBox="0 0 24 24" aria-hidden="true">' + (paths[name] || "") + "</svg>";
  }

  function figuresHtml(q, placement) {
    var list = q.figures || (q.figure ? [q.figure] : []);
    return list.filter(function (f) {
      if (!f || !f.src) return false;
      var p = f.placement || "question";
      if (placement === "answer") return p === "answer" || p === "solution";
      return p === placement;
    }).map(function (f) {
      return (
        '<figure class="q-figure">' +
        '<img src="' + esc(f.src) + '" alt="' + esc(f.alt || "") + '">' +
        (f.caption ? "<figcaption>" + esc(f.caption) + "</figcaption>" : "") +
        "</figure>"
      );
    }).join("");
  }

  function questionCard(q, chapter, options) {
    options = options || {};
    var ansId = "ans-" + q.id;
    var marks = q.marksLabel
      ? '<span class="badge badge-marks">' + esc(q.marksLabel) + "</span>"
      : "";
    var tags = options.exam ? "" : (q.examTags || []).map(function (t) {
      return '<span class="badge badge-exam">' + esc(t) + "</span>";
    }).join("");
    var authoredBadge = (!options.exam && q.source && q.source.keyStatus === "authored")
      ? '<span class="badge badge-authored">Solution authored by PYQ Lab — HSSLive publishes no key</span>'
      : "";
    var topics = options.exam ? "" : (q.topics || []).map(function (t) {
      var titleAttr = t.years && t.years.length ? ' title="' + esc(yearsLabel(t.years)) + '"' : "";
      return '<span class="chip"' + titleAttr + ">" + esc(t.name || t.text || t.fullName || "") + "</span>";
    }).join("");

    return (
      '<article class="q-card" id="' + esc(q.id) + '" data-qid="' + esc(q.id) + '">' +
        '<div class="q-top">' +
          '<div class="q-index" aria-hidden="true">' + (options.index || q.number) + "</div>" +
          '<div class="q-head">' +
            '<div class="q-badges">' + marks + tags + authoredBadge + "</div>" +
            (topics ? '<div class="q-topic">' + topics + "</div>" : "") +
            '<div class="q-text">' + (q.questionHtml || "") + "</div>" +
          "</div>" +
        "</div>" +
        figuresHtml(q, "question") +
        '<div class="q-actions">' +
          '<button class="reveal-btn" type="button" data-action="toggle-answer" ' +
            'data-target="' + esc(ansId) + '" aria-controls="' + esc(ansId) + '" aria-expanded="false">' +
            icon("eye") + '<span>Show solution</span>' +
          "</button>" +
          '<span class="hint">Attempt it first, then check the model answer.</span>' +
        "</div>" +
        '<div class="answer" id="' + esc(ansId) + '" hidden>' +
          '<div class="answer-label">Model answer</div>' +
          '<ol class="steps">' + (q.stepsHtml || []).map(function (s) {
            return "<li>" + s + "</li>";
          }).join("") + "</ol>" +
          figuresHtml(q, "answer") +
          (q.finalAnswerHtml
            ? '<div class="final-answer"><span class="label">Final answer</span>' + q.finalAnswerHtml + "</div>"
            : "") +
          (q.boardTipHtml || q.boardTip
            ? '<div class="board-tip"><strong>Board tip:</strong> ' + (q.boardTipHtml || esc(q.boardTip)) + "</div>"
            : "") +
        "</div>" +
      "</article>"
    );
  }

  function physicsBankTag(ch) {
    if (SUBJECT.key !== "physics") return "";
    if (ch.number <= 10) {
      return '<span class="badge badge-exam">Ch 1–10: All-years PYQs (2009–2026)</span>';
    }
    return '<span class="badge badge-authored">Ch 11–14: Curated six-paper selection</span>';
  }

  function chapterCard(ch) {
    var qn = ch.questions.length;
    var tn = ch.topics.length;
    var hf = SUBJECT.hasTopicTable ? ch.topics.filter(function (t) { return t.freq === "HIGH"; }).length : 0;
    var physTag = physicsBankTag(ch);
    return (
      '<a class="chapter-card" href="' + chapterHref(ch.number) + '">' +
        '<span class="chapter-num">' + ch.number + "</span>" +
        "<h3>" + esc(ch.title) + "</h3>" +
        '<div class="chapter-meta">' +
          '<span class="chip">' + plural(qn, "question") + "</span>" +
          '<span class="chip">' + plural(tn, SUBJECT.cardTopicUnit) + "</span>" +
          (hf ? '<span class="chip">' + hf + " high-frequency</span>" : "") +
          physTag +
        "</div>" +
        '<span class="go" aria-hidden="true">&rarr;</span>' +
      "</a>"
    );
  }

  function topicsBlock(ch) {
    var covered = 0;
    var rows = ch.topics.map(function (t) {
      if (t.covered) covered++;
      return (
        '<tr class="' + (t.covered ? "covered" : "") + '">' +
          '<td class="t-text">' + esc(t.text) +
            '<span class="t-years-inline">' +
              (t.marks ? esc(t.marks) + " marks" : "") +
              (t.marks && t.years.length ? " · " : "") +
              (t.years.length ? "Asked in: " + esc(yearsLabel(t.years)) : "") +
            "</span></td>" +
          '<td>' + freqBadge(t.freq) + "</td>" +
          '<td class="t-marks">' + esc(t.marks || "—") + "</td>" +
          '<td class="t-years">' + esc(yearsLabel(t.years)) + "</td>" +
        "</tr>"
      );
    }).join("");

    return (
      '<details class="topics-block" open>' +
        '<summary class="topics-summary">' +
          "<h2>Repeated topics in PDF 1 <span class=\"hint\">" +
            covered + " of " + ch.topics.length + " covered by this chapter&rsquo;s questions</span></h2>" +
          '<span class="chev" aria-hidden="true">' + icon("chev") + "</span>" +
        "</summary>" +
        '<div class="topics-body">' +
          '<table class="topics-table">' +
            "<thead><tr><th>Topic as printed</th><th>Repeated</th><th>Marks</th><th>Asked in</th></tr></thead>" +
            "<tbody>" + rows + "</tbody>" +
          "</table>" +
          '<div class="legend">' +
            freqBadge("HIGH") + freqBadge("MEDIUM") + freqBadge("SINGLE") + freqBadge("NUMERICAL") +
            '<span class="chip">✓ = covered by a question below</span>' +
          "</div>" +
        "</div>" +
      "</details>"
    );
  }

  function mathsTopicsBlock(ch) {
    if (!ch.topics || !ch.topics.length) return "";
    var counts = {};
    ch.questions.forEach(function (q) {
      (q.topicIds || []).forEach(function (tid) {
        counts[tid] = (counts[tid] || 0) + 1;
      });
    });
    var chips = ch.topics.map(function (t) {
      var n = counts[t.id] || 0;
      var label = t.text || t.name || t.id;
      return '<span class="chip">' + esc(label) + (n ? " (" + n + ")" : "") + "</span>";
    }).join("");
    return (
      '<details class="topics-block" open>' +
        '<summary class="topics-summary">' +
          "<h2>Syllabus topics <span class=\"hint\">" +
            plural(ch.topics.length, "topic") + " in this chapter</span></h2>" +
          '<span class="chev" aria-hidden="true">' + icon("chev") + "</span>" +
        "</summary>" +
        '<div class="topics-body"><div class="legend">' + chips + "</div></div>" +
      "</details>"
    );
  }

  function mathsQuestionYear(q) {
    if (q.source && q.source.year) return String(q.source.year);
    var tags = q.examTags || [];
    for (var i = 0; i < tags.length; i++) {
      var m = String(tags[i]).match(/\b(19|20)\d{2}\b/);
      if (m) return m[0];
    }
    return "";
  }

  function mathsYearGroupsHtml(ch) {
    var byYear = {};
    var years = [];
    ch.questions.forEach(function (q) {
      var yr = mathsQuestionYear(q) || "undated";
      if (!byYear[yr]) {
        byYear[yr] = [];
        years.push(yr);
      }
      byYear[yr].push(q);
    });
    years.sort(function (a, b) {
      if (a === "undated") return 1;
      if (b === "undated") return -1;
      return Number(b) - Number(a);
    });
    return years.map(function (yr) {
      var list = byYear[yr];
      var heading = yr === "undated" ? "Other questions" : "Exam year " + yr;
      var cards = list.map(function (q) {
        return questionCard(q, ch, { index: q.number });
      }).join("");
      return (
        '<div class="section-head"><h2>' + esc(heading) + "</h2><p>" + plural(list.length, "question") + "</p></div>" +
        '<div class="q-list">' + cards + "</div>"
      );
    }).join("");
  }

  /* ---------------- home ---------------- */

  function renderHome() {
    if (!DATA) return renderNoData();
    var totalQ = DATA.meta.totalQuestions;
    var totalT = DATA.meta.totalTopics;
    var hf = SUBJECT.hasTopicTable ? (DATA.meta.highFrequencyTopics || 0) : 0;
    var cards = DATA.chapters.map(chapterCard).join("");
    var notesHtml = SUBJECT.heroNotes.map(function (n) {
      return '<div class="hero-note"><h2>' + esc(n.title) + "</h2><p>" + esc(n.body) + "</p></div>";
    }).join("");
    var promoHtml = SUBJECT.examEnabled
      ? '<section class="exam-promo">' +
          "<div><h2>Sit a mock exam</h2>" +
            "<p>A shuffled question paper mixing chapters and topics — exam-style sections with internal choice, a timer, and a printable A4 practice sheet with a separate answer key.</p></div>" +
          '<a class="btn btn-primary" href="' + href("exam") + '">Generate a paper</a>' +
        "</section>"
      : "";

    main.innerHTML =
      '<div class="wrap">' +
        '<section class="hero">' +
          '<div class="hero-grid">' +
            "<div>" +
              '<p class="eyebrow">' + esc(SUBJECT.eyebrow) + "</p>" +
              "<h1>" + SUBJECT.heroTitleHtml + "</h1>" +
              '<p class="hero-lede">' + esc(SUBJECT.heroLede) + "</p>" +
              '<ul class="hero-stats">' +
                "<li><strong>" + DATA.chapters.length + "</strong> chapters</li>" +
                "<li><strong>" + totalQ + "</strong> solved questions</li>" +
                "<li><strong>" + totalT + "</strong> " + esc(SUBJECT.topicStatLabel) + "</li>" +
                (hf ? "<li><strong>" + hf + "</strong> high-frequency topics</li>" : "") +
                "<li><strong>Offline</strong> no internet needed</li>" +
              "</ul>" +
            "</div>" +
            "<div>" + notesHtml + "</div>" +
          "</div>" +
        "</section>" +

        '<section class="search-panel" aria-label="Search questions">' +
          '<form class="search-row" data-search-form="home" role="search">' +
            '<div class="search-field">' +
              icon("search").replace("<svg", '<svg class="search-icon"') +
              '<label class="visually-hidden" for="home-q" style="position:absolute;left:-9999px">Search questions</label>' +
              '<input id="home-q" name="q" type="search" placeholder="' + esc(SUBJECT.searchPlaceholder) + '" autocomplete="off">' +
            "</div>" +
            '<button class="btn btn-primary" type="submit">Search</button>' +
          "</form>" +
          '<p class="search-meta">Search all ' + totalQ + " questions, or browse the " + DATA.chapters.length + " chapters below.</p>" +
        "</section>" +

        promoHtml +

        '<div class="section-head"><h2>Browse by chapter</h2><p>' + esc(SUBJECT.chaptersSub(DATA.chapters.length)) + "</p></div>" +
        '<div class="chapter-grid">' + cards + "</div>" +
      "</div>";

    setTitle("");
    bindHomeSearch();
  }

  function bindHomeSearch() {
    var form = main.querySelector('[data-search-form="home"]');
    if (!form) return;
    form.addEventListener("submit", function (event) {
      event.preventDefault();
      var q = form.querySelector('input[name="q"]').value.trim();
      navigate(href("search") + (q ? "?q=" + encodeURIComponent(q) : ""));
    });
  }

  /* ---------------- chapter ---------------- */

  function renderChapter(number, qid) {
    if (!DATA) return renderNoData();
    var ch = getChapter(number);
    if (!ch) return renderNotFound();

    var bodyHtml;
    if (SUBJECT.hasTopicTable) {
      var qHtml = ch.questions.map(function (q) {
        return questionCard(q, ch, { index: q.number });
      }).join("");
      bodyHtml =
        topicsBlock(ch) +
        '<div class="section-head"><h2>Practice questions</h2><p>' +
          plural(ch.questions.length, "question") + " · " +
          plural(ch.topics.length, SUBJECT.cardTopicUnit) + "</p></div>" +
        '<div class="q-list">' + qHtml + "</div>";
    } else {
      bodyHtml = mathsTopicsBlock(ch) + mathsYearGroupsHtml(ch);
    }

    var physTag = physicsBankTag(ch);
    var physNotice = (SUBJECT.key === "physics" && ch.number >= 11)
      ? '<div class="notice"><strong>Ch 11–14: Curated six-paper selection (2018, 2019, 2020, 2022, 2023, 2025).</strong> These chapters keep the curated selection (2021, 2024 and 2026 are not part of that six-paper topic selection); individual cards carry printed exam tags, mostly 2021–2025, and some are undated, while Chapters 1–10 are an all-years PYQ bank (2009–2026).</div>'
      : "";

    main.innerHTML =
      '<div class="wrap">' +
        '<nav class="breadcrumbs" aria-label="Breadcrumb"><a href="' + href("") + '">Chapters</a><span aria-hidden="true">/</span><span>Chapter ' + ch.number + "</span></nav>" +
        '<header class="chapter-head">' +
          "<div>" +
            '<p class="eyebrow">Chapter ' + ch.number + "</p>" +
            '<h1 class="page-title">' + esc(ch.title) + "</h1>" +
            '<p class="page-lede">' + esc(ch.blurb || "") + "</p>" +
            (physTag ? '<div class="q-badges" style="margin-top:10px">' + physTag + "</div>" : "") +
          "</div>" +
          '<div class="chapter-actions">' +
            '<button class="btn" type="button" data-action="show-all">Show all answers</button>' +
            '<button class="btn" type="button" data-action="hide-all">Hide all answers</button>' +
            '<a class="btn" href="' + href("print/" + ch.number) + '">' + icon("print") + " Practice sheet</a>" +
            '<a class="btn" href="' + href("print/" + ch.number + "/key") + '">Answer key</a>' +
          "</div>" +
        "</header>" +
        physNotice +
        bodyHtml +
      "</div>";

    setTitle("Chapter " + ch.number + " · " + ch.title);

    if (qid) {
      var target = document.getElementById(qid);
      if (!target) {
        for (var qi = 0; qi < ch.questions.length; qi++) {
          var qAliases = ch.questions[qi].aliases;
          if (qAliases && qAliases.indexOf(qid) !== -1) {
            target = document.getElementById(ch.questions[qi].id);
            break;
          }
        }
      }
      if (target) {
        target.classList.add("is-target");
        requestAnimationFrame(function () {
          target.scrollIntoView({ block: "start", behavior: "smooth" });
        });
        setTimeout(function () { target.classList.remove("is-target"); }, 3200);
      }
    }
  }

  /* ---------------- search ---------------- */

  function questionSearchYears(item) {
    if (SUBJECT.hasTopicTable) return (item.topicYears || []).map(String);
    var out = [];
    var yr = mathsQuestionYear(item);
    if (yr) out.push(yr);
    (item.examTags || []).forEach(function (t) {
      var m = String(t).match(/\b(19|20)\d{2}\b/);
      if (m && out.indexOf(m[0]) === -1) out.push(m[0]);
    });
    if (!out.length && item.topicYears) {
      item.topicYears.forEach(function (y) {
        var s = String(y);
        if (out.indexOf(s) === -1) out.push(s);
      });
    }
    return out;
  }

  function availableSearchYears() {
    if (DATA && DATA.meta && DATA.meta.years && DATA.meta.years.length) return DATA.meta.years;
    var set = {};
    flat.forEach(function (item) {
      questionSearchYears(item).forEach(function (y) { set[y] = true; });
    });
    return Object.keys(set).sort(function (a, b) { return Number(a) - Number(b); });
  }

  function searchQuestions(params) {
    var q = (params.get("q") || "").trim().toLowerCase();
    var chapter = params.get("chapter") || "";
    var marks = params.get("marks") || "";
    var year = params.get("year") || "";
    var tokens = q ? q.split(/\s+/).filter(Boolean) : [];

    return flat.filter(function (item) {
      if (chapter && String(item.chapterNumber) !== chapter) return false;
      if (marks) {
        if (String(item.marksValue) !== marks) return false;
      }
      if (year && questionSearchYears(item).indexOf(year) === -1) return false;
      if (tokens.length) {
        var hay = item.searchText || "";
        for (var i = 0; i < tokens.length; i++) {
          if (hay.indexOf(tokens[i]) === -1) return false;
        }
      }
      return true;
    });
  }

  var SEARCH_MARK_LABELS = {
    "1": "1 mark",
    "1.5": "1½ marks",
    "2.5": "2½ marks"
  };

  function searchMarkLabel(value) {
    return SEARCH_MARK_LABELS[value] || (value + " marks");
  }

  function renderSearch(params) {
    if (!DATA) return renderNoData();
    var q = params.get("q") || "";
    var chapter = params.get("chapter") || "";
    var marks = params.get("marks") || "";
    var year = params.get("year") || "";
    var results = searchQuestions(params);

    var chapterOptions = DATA.chapters.map(function (ch) {
      return '<option value="' + ch.number + '"' + (String(ch.number) === chapter ? " selected" : "") + ">" +
        "Ch " + ch.number + " · " + esc(ch.title) + "</option>";
    }).join("");

    var yearOptions = availableSearchYears().map(function (y) {
      return '<option value="' + y + '"' + (String(y) === year ? " selected" : "") + ">" + y + "</option>";
    }).join("");

    var resultHtml = results.length
      ? results.map(function (item) {
          var snippet = item.questionPlain || "";
          if (snippet.length > 190) snippet = snippet.slice(0, 187) + "…";
          return (
            '<a class="chapter-card" href="' + chapterHref(item.chapterNumber) + "/q/" + encodeURIComponent(item.id) + '">' +
              '<span class="chapter-num">' + item.chapterNumber + "</span>" +
              "<h3>Ch " + item.chapterNumber + " · " + esc(item.chapterTitle) + "</h3>" +
              '<p class="page-lede" style="font-size:13.5px;margin:0;color:var(--ink-soft)">' + esc(snippet) + "</p>" +
              '<div class="chapter-meta">' +
                (item.marksLabel ? '<span class="chip">' + esc(item.marksLabel) + "</span>" : "") +
                (item.topics || []).slice(0, 2).map(function (t) {
                  return '<span class="chip">' + esc(t.name || t.text || t.fullName || "") + "</span>";
                }).join("") +
              "</div>" +
              '<span class="go" aria-hidden="true">&rarr;</span>' +
            "</a>"
          );
        }).join("")
      : '<div class="empty"><h2>No questions match</h2><p>Try a shorter keyword, or clear the filters.</p><p><a class="btn" href="' + href("search") + '">Clear search</a></p></div>';

    main.innerHTML =
      '<div class="wrap">' +
        '<nav class="breadcrumbs" aria-label="Breadcrumb"><a href="' + href("") + '">Chapters</a><span aria-hidden="true">/</span><span>Search</span></nav>' +
        '<header class="page-head"><p class="eyebrow">Search</p><h1 class="page-title">Find a question</h1>' +
          '<p class="page-lede">' + esc(SUBJECT.searchLede) + "</p></header>" +
        '<section class="search-panel">' +
          '<form data-search-form="results" role="search">' +
            '<div class="search-row">' +
              '<div class="search-field">' + icon("search") +
                '<label for="search-q" style="position:absolute;left:-9999px">Search questions</label>' +
                '<input id="search-q" name="q" type="search" value="' + esc(q) + '" placeholder="Search questions…" autocomplete="off">' +
              "</div>" +
              '<button class="btn btn-primary" type="submit">Search</button>' +
              '<a class="search-clear" href="' + href("search") + '">Clear</a>' +
            "</div>" +
            '<div class="filter-row">' +
              '<label class="filter">Chapter<select name="chapter"><option value="">All chapters</option>' + chapterOptions + "</select></label>" +
              '<label class="filter">Marks<select name="marks">' +
                '<option value="">Any marks</option>' +
                SUBJECT.searchMarks.map(function (m) {
                  return '<option value="' + m + '"' + (marks === m ? " selected" : "") + ">" + esc(searchMarkLabel(m)) + "</option>";
                }).join("") +
              "</select></label>" +
              '<label class="filter">' + esc(SUBJECT.searchYearLabel) + '<select name="year"><option value="">Any year</option>' + yearOptions + "</select></label>" +
            "</div>" +
            '<p class="search-meta">' + (q ? "Results for “" + esc(q) + "” · " : "") + plural(results.length, "question") + " found</p>" +
          "</form>" +
        "</section>" +
        '<div class="chapter-grid">' + resultHtml + "</div>" +
      "</div>";

    setTitle("Search");
    bindResultsForm();
  }

  function bindResultsForm() {
    var form = main.querySelector('[data-search-form="results"]');
    if (!form) return;
    form.addEventListener("submit", function (event) {
      event.preventDefault();
      submitResultsForm(form);
    });
    Array.prototype.forEach.call(form.querySelectorAll("select"), function (select) {
      select.addEventListener("change", function () { submitResultsForm(form); });
    });
  }

  function submitResultsForm(form) {
    var params = new URLSearchParams();
    ["q", "chapter", "marks", "year"].forEach(function (name) {
      var field = form.querySelector('[name="' + name + '"]');
      var val = field ? field.value.trim() : "";
      if (val) params.set(name, val);
    });
    navigate(href("search") + (params.toString() ? "?" + params.toString() : ""));
  }

  /* ---------------- print ---------------- */

  function renderPrint(number, withAnswers) {
    if (!DATA) return renderNoData();
    var ch = getChapter(number);
    if (!ch) return renderNotFound();

    var totalMarks = ch.questions.reduce(function (sum, q) {
      return sum + (q.marksValue || 0);
    }, 0);

    var questions = ch.questions.map(function (q, index) {
      var marks = q.marksLabel ? '<span class="q-marks">' + esc(q.marksLabel) + "</span>" : "";
      var authoredNote = (withAnswers && q.source && q.source.keyStatus === "authored")
        ? '<div style="font-size:11px;color:var(--muted);margin-bottom:4px">Solution authored by PYQ Lab — HSSLive publishes no key</div>'
        : "";
      return (
        '<div class="sheet-q">' +
          '<div class="q-line">' + marks + "<strong>" + (index + 1) + ".</strong> " + (q.questionHtml || "") + "</div>" +
          figuresHtml(q, "question") +
          (withAnswers
            ? '<div class="sheet-answer">' +
                authoredNote +
                '<ol class="steps">' + (q.stepsHtml || []).map(function (s) { return "<li>" + s + "</li>"; }).join("") + "</ol>" +
                figuresHtml(q, "answer") +
                (q.finalAnswerHtml ? '<div class="final-answer"><span class="label">Final answer</span>' + q.finalAnswerHtml + "</div>" : "") +
              "</div>"
            : "") +
        "</div>"
      );
    }).join("");

    main.innerHTML =
      '<div class="wrap print-view">' +
        '<div class="print-toolbar">' +
          '<div><strong>' + (withAnswers ? "Answer key" : "Practice sheet") + " · Chapter " + ch.number + "</strong>" +
            '<p>Use your browser’s print dialog to save as PDF or print on A4.</p></div>' +
          '<div class="chapter-actions">' +
            '<button class="btn btn-primary" type="button" data-action="print">' + icon("print") + " Print now</button>" +
            '<a class="btn" href="' + href("chapter/" + ch.number) + '">' + icon("back") + " Back to chapter</a>" +
            '<a class="btn" href="' + href("print/" + ch.number + (withAnswers ? "" : "/key")) + '">' +
              (withAnswers ? "Practice sheet" : "Answer key") + "</a>" +
          "</div>" +
        "</div>" +
        '<div class="paper-sheet' + (withAnswers ? " answers-page" : " practice-sheet") + '">' +
          "<h1>PYQ Lab</h1>" +
          '<p class="sheet-sub">' + esc(SUBJECT.sheetSubPrefix) + " · Chapter " + ch.number + "</p>" +
          "<h1>" + esc(ch.title) + "</h1>" +
          '<div class="sheet-meta"><span>' + plural(ch.questions.length, "question") + "</span>" +
            "<span>" + (totalMarks ? "Total printed marks: " + totalMarks : "Attempt all questions") + "</span>" +
            "<span>" + (withAnswers ? "Answer key" : "Name / date: ______________________") + "</span></div>" +
          questions +
          '<div class="sheet-footer">' + esc(SUBJECT.sheetFooter) + "</div>" +
        "</div>" +
      "</div>";

    setTitle((withAnswers ? "Answer key" : "Practice sheet") + " · Chapter " + ch.number);
  }

  /* ---------------- mock exam ---------------- */

  var EXAM_SPECS = {
    physics: {
      presets: {
        half: { label: "Half-Yearly", formLabel: "Half-Yearly · Ch 1–7", chapters: [1, 2, 3, 4, 5, 6, 7] },
        annual: { label: "Annual", formLabel: "Annual · all 14 chapters", chapters: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14] }
      },
      sections: [
        { key: "A", value: 1, frac: 0.10, extra: 0, title: "Section A" },
        { key: "B", value: 2, frac: 0.20, extra: 2, title: "Section B" },
        { key: "C", value: 3, frac: 0.30, extra: 2, title: "Section C" },
        { key: "D", value: 4, frac: 0.25, extra: 1, title: "Section D" },
        { key: "E", value: 5, frac: 0.15, extra: 1, title: "Section E" }
      ],
      defaultTotal: 60,
      defaultTime: 150,
      formNote: "Half-Yearly and Annual tick their chapters automatically; choose Custom to mix any chapters you like.",
      howItWorks: function (n) {
        return (
          "<li>Choose Half-Yearly (Ch 1–7), Annual (all " + n + ") or any custom mix of chapters.</li>" +
          "<li>Questions are shuffled across chapters and topics into Sections A–E by marks, with “answer any N” internal choice like a real paper.</li>"
        );
      },
      convention:
        "Where a question has no printed mark, it defaults to 1 mark in Section A (or the lower end of any topic weight). " +
        "Fractional-mark (1½, 2½) questions are excluded from mock papers. Generated practice paper from the PYQ Lab bank — not an official board paper."
    },
    chem: {
      presets: {
        half: { label: "Units 1–4", formLabel: "Units 1–4 · Ch 1–4", chapters: [1, 2, 3, 4] },
        annual: { label: "All 7 units", formLabel: "All 7 units · Ch 1–7", chapters: [1, 2, 3, 4, 5, 6, 7] }
      },
      sections: [
        { key: "A", value: 1, frac: 0.13, extra: 0, title: "Section A" },
        { key: "B", value: 2, frac: 0.28, extra: 2, title: "Section B" },
        { key: "C", value: 3, frac: 0.35, extra: 2, title: "Section C" },
        { key: "D", value: 4, frac: 0.24, extra: 1, title: "Section D" }
      ],
      defaultTotal: 60,
      defaultTime: 120,
      formNote: "Units 1–4 and All 7 units tick their chapters automatically; choose Custom to mix any chapters you like.",
      howItWorks: function () {
        return (
          "<li>Choose Units 1–4 (Ch 1–4), All 7 units (Ch 1–7) or any custom mix of chapters.</li>" +
          "<li>Questions are shuffled across chapters and topics into Sections A–D by marks (1–4 marks), with “answer any N” internal choice like a real paper.</li>"
        );
      },
      convention:
        "Only questions with whole-number printed marks (1, 2, 3 or 4 marks) are included; fractional-mark (1½, 2½) and unprinted-mark questions are excluded. Generated practice paper from the PYQ Lab bank — not an official board paper."
    }
  };
  var examTimer = { interval: null, total: 0, remaining: 0, running: false };

  function currentExamSpec() {
    return EXAM_SPECS[SUBJECT.key] || EXAM_SPECS.physics;
  }

  /* Deterministic PRNG so a paper code (seed) reproduces the same paper. */
  function seededRandom(seed) {
    var str = String(seed);
    var h = 1779033703 ^ str.length;
    for (var i = 0; i < str.length; i++) {
      h = Math.imul(h ^ str.charCodeAt(i), 3432918353);
      h = (h << 13) | (h >>> 19);
    }
    return function () {
      h = Math.imul(h ^ (h >>> 16), 2246822507);
      h = Math.imul(h ^ (h >>> 13), 3266489909);
      h ^= h >>> 16;
      return (h >>> 0) / 4294967296;
    };
  }

  function shuffled(list, rng) {
    var arr = list.slice();
    for (var i = arr.length - 1; i > 0; i--) {
      var j = Math.floor(rng() * (i + 1));
      var tmp = arr[i]; arr[i] = arr[j]; arr[j] = tmp;
    }
    return arr;
  }

  /* Physics uses printed marks or fallback (topic weight or 1); Chemistry uses exact integer printed marks (1–4). */
  function examMarks(q) {
    if (SUBJECT.key === "chem") return q.marksValue;
    if (q.marksValue != null) return q.marksValue;
    var raw = (q.topics && q.topics[0] && q.topics[0].marks) || "";
    var nums = String(raw).match(/\d+(?:\.\d+)?/g);
    if (nums && nums.length) return parseFloat(nums[0]);
    return 1;
  }

  function examBucket(marks) {
    if (SUBJECT.key === "chem") {
      if (marks === 1) return "A";
      if (marks === 2) return "B";
      if (marks === 3) return "C";
      if (marks === 4) return "D";
      return null;
    }
    if (marks <= 1) return "A";
    if (marks === 2) return "B";
    if (marks === 3) return "C";
    if (marks === 4) return "D";
    if (marks >= 5 && marks === Math.floor(marks)) return "E";
    return null;
  }

  function examConfig(params) {
    var spec = currentExamSpec();
    var preset = params.get("preset") || "half";
    if (preset !== "half" && preset !== "annual" && preset !== "custom") preset = "half";
    var maxChapters = DATA ? DATA.chapters.length : spec.presets.annual.chapters.length;
    var chapters;
    if (preset === "custom") {
      chapters = (params.get("ch") || "").split(",")
        .map(function (n) { return parseInt(n, 10); })
        .filter(function (n, i, arr) { return n >= 1 && n <= maxChapters && arr.indexOf(n) === i; })
        .sort(function (a, b) { return a - b; });
      if (!chapters.length) chapters = spec.presets.annual.chapters.slice();
    } else {
      chapters = spec.presets[preset].chapters.slice();
    }
    var total = parseInt(params.get("total"), 10);
    if (!(total >= 10 && total <= 100)) total = spec.defaultTotal;
    var time = parseInt(params.get("time"), 10);
    if (!(time >= 30 && time <= 240)) time = spec.defaultTime;
    var seed = (params.get("seed") || "").trim().slice(0, 24);
    return { preset: preset, chapters: chapters, total: total, time: time, seed: seed };
  }

  function examQuery(config, withSeed) {
    var params = new URLSearchParams();
    params.set("preset", config.preset);
    if (config.preset === "custom") params.set("ch", config.chapters.join(","));
    params.set("total", String(config.total));
    params.set("time", String(config.time));
    if (withSeed && config.seed) params.set("seed", config.seed);
    return params.toString();
  }

  function newSeed() {
    return Math.random().toString(36).slice(2, 8) + Date.now().toString(36).slice(-4);
  }

  function presetLabel(config) {
    if (config.preset === "custom") return "Custom · Ch " + config.chapters.join(", ");
    return currentExamSpec().presets[config.preset].label;
  }

  function timeLabel(minutes) {
    var h = Math.floor(minutes / 60);
    var m = minutes % 60;
    return (h ? h + " h" : "") + (h && m ? " " : "") + (m ? m + " min" : "");
  }

  function buildPaper(config) {
    var spec = currentExamSpec();
    var rng = seededRandom(config.seed || "pyqlab");
    var groups = {};
    spec.sections.forEach(function (sec) { groups[sec.key] = []; });
    flat.forEach(function (q) {
      if (config.chapters.indexOf(q.chapterNumber) === -1) return;
      var bucket = examBucket(examMarks(q));
      if (bucket && groups[bucket]) groups[bucket].push(q);
    });
    Object.keys(groups).forEach(function (key) {
      groups[key] = shuffled(groups[key], rng);
    });

    var plan = spec.sections.map(function (sec) {
      var avail = groups[sec.key].length;
      var answered = Math.min(Math.round(config.total * sec.frac / sec.value), avail);
      var printed = Math.min(answered + sec.extra, avail);
      return { sec: sec, answered: answered, printed: printed, avail: avail };
    });

    function totalOf() {
      var sum = 0;
      plan.forEach(function (p) {
        for (var i = 0; i < p.answered; i++) sum += examMarks(groups[p.sec.key][i]);
      });
      return sum;
    }

    var guard = 0;
    while (totalOf() < config.total && guard++ < 300) {
      var grew = false;
      for (var i = 0; i < plan.length; i++) {
        var p = plan[i];
        if (p.answered >= p.avail) continue;
        if (totalOf() + examMarks(groups[p.sec.key][p.answered]) > config.total) continue;
        p.answered++;
        if (p.printed < p.answered) p.printed = p.answered;
        grew = true;
        break;
      }
      if (!grew) break;
    }
    guard = 0;
    while (totalOf() > config.total && guard++ < 300) {
      var shrank = false;
      for (var j = 0; j < plan.length; j++) {
        var pj = plan[j];
        if (pj.answered <= 0) continue;
        pj.answered--;
        if (pj.printed > pj.answered + pj.sec.extra) pj.printed = pj.answered + pj.sec.extra;
        shrank = true;
        break;
      }
      if (!shrank) break;
    }

    var number = 0;
    var totalMarks = 0;
    var printedCount = 0;
    var sections = [];
    plan.forEach(function (p) {
      if (!p.printed) return;
      var questions = groups[p.sec.key].slice(0, p.printed).map(function (q) {
        number++;
        return { q: q, number: number, marks: examMarks(q) };
      });
      var answeredMarks = 0;
      for (var i = 0; i < p.answered; i++) answeredMarks += questions[i].marks;
      totalMarks += answeredMarks;
      printedCount += questions.length;
      sections.push({
        key: p.sec.key,
        title: p.sec.title,
        answered: p.answered,
        printed: p.printed,
        choice: p.printed > p.answered,
        answeredMarks: answeredMarks,
        questions: questions
      });
    });
    return { config: config, sections: sections, totalMarks: totalMarks, printedCount: printedCount };
  }

  function sectionMarksInfo(sec) {
    var values = sec.questions.map(function (x) { return x.marks; });
    var uniform = values.every(function (m) { return m === values[0]; });
    var lo = Math.min.apply(null, values);
    var hi = Math.max.apply(null, values);
    return {
      uniform: uniform,
      each: uniform ? plural(values[0], "mark") + " each" : lo + "–" + hi + " marks as printed"
    };
  }

  function examChoiceLine(sec) {
    if (!sec.choice) return "Answer all questions.";
    var info = sectionMarksInfo(sec);
    var line = "Answer any " + sec.answered + " of the following " + sec.printed + " questions";
    if (info.uniform) line += " (" + sec.answered + " × " + sec.questions[0].marks + " = " + sec.answeredMarks + " marks)";
    return line + ".";
  }

  /* ----- timer ----- */

  function stopExamTimer() {
    if (examTimer.interval) { clearInterval(examTimer.interval); examTimer.interval = null; }
    examTimer.running = false;
  }

  function formatClock(seconds) {
    var s = Math.max(0, seconds);
    var h = Math.floor(s / 3600);
    var m = Math.floor((s % 3600) / 60);
    var sec = s % 60;
    function pad(n) { return (n < 10 ? "0" : "") + n; }
    return (h ? h + ":" : "") + pad(m) + ":" + pad(sec);
  }

  function updateTimerDisplay() {
    var clock = document.getElementById("exam-timer-clock");
    if (clock) {
      clock.textContent = examTimer.remaining <= 0 ? "Time up" : formatClock(examTimer.remaining);
      clock.classList.toggle("timer-low", examTimer.remaining > 0 && examTimer.remaining <= 300);
    }
    var toggle = document.querySelector('[data-action="timer-toggle"]');
    if (toggle) {
      toggle.querySelector("span").textContent = examTimer.running ? "Pause" : "Start";
      toggle.disabled = examTimer.remaining <= 0;
    }
  }

  function startExamTimer() {
    if (examTimer.running || examTimer.remaining <= 0) return;
    examTimer.running = true;
    examTimer.interval = setInterval(function () {
      examTimer.remaining--;
      updateTimerDisplay();
      if (examTimer.remaining <= 0) stopExamTimer();
    }, 1000);
    updateTimerDisplay();
  }

  /* ----- exam page ----- */

  function examConfigForm(config) {
    var spec = currentExamSpec();
    var annualLabel = SUBJECT.key === "physics"
      ? "Annual · all " + DATA.chapters.length + " chapters"
      : spec.presets.annual.formLabel;
    var presetOptions = [
      { value: "half", label: spec.presets.half.formLabel },
      { value: "annual", label: annualLabel },
      { value: "custom", label: "Custom · pick chapters" }
    ].map(function (o) {
      return '<option value="' + o.value + '"' + (config.preset === o.value ? " selected" : "") + ">" + o.label + "</option>";
    }).join("");

    var totalOptions = [20, 30, 40, 50, 60, 70, 80].map(function (m) {
      return '<option value="' + m + '"' + (config.total === m ? " selected" : "") + ">" + m + " marks</option>";
    }).join("");

    var timeOptions = [60, 90, 120, 150, 180].map(function (t) {
      return '<option value="' + t + '"' + (config.time === t ? " selected" : "") + ">" + timeLabel(t) + "</option>";
    }).join("");

    var boxes = DATA.chapters.map(function (ch) {
      var checked = config.chapters.indexOf(ch.number) !== -1;
      return '<label><input type="checkbox" name="ch" value="' + ch.number + '"' + (checked ? " checked" : "") + ">" +
        '<span>Ch ' + ch.number + " · " + esc(ch.title) + "</span></label>";
    }).join("");

    return (
      '<details class="exam-config"' + (config.seed ? "" : " open") + ">" +
        '<summary>' + icon("chev") + " Paper settings — " + esc(presetLabel(config)) + ", " + config.total + " marks, " + timeLabel(config.time) + "</summary>" +
        '<div class="exam-form-body">' +
          '<form data-exam-form>' +
            '<div class="filter-row">' +
              '<label class="filter">Paper type<select name="preset">' + presetOptions + "</select></label>" +
              '<label class="filter">Maximum marks<select name="total">' + totalOptions + "</select></label>" +
              '<label class="filter">Time limit<select name="time">' + timeOptions + "</select></label>" +
              '<label class="filter">Paper code (optional)<input type="text" name="seed" maxlength="24" placeholder="Paste a code to reproduce a paper" ' +
                'style="border:1px solid var(--rule-strong);border-radius:8px;padding:7px 10px;font-size:13.5px;min-width:220px"></label>' +
            "</div>" +
            '<div class="exam-chapters">' + boxes + "</div>" +
            '<p class="search-meta">' + esc(spec.formNote) + "</p>" +
            '<button class="btn btn-primary" type="submit">' + icon("shuffle") + " Generate paper</button>" +
          "</form>" +
        "</div>" +
      "</details>"
    );
  }

  function renderExam(params) {
    if (!DATA) return renderNoData();
    stopExamTimer();
    var spec = currentExamSpec();
    var config = examConfig(params);
    var paper = config.seed ? buildPaper(config) : null;
    var baseQuery = examQuery(config, true);

    var html =
      '<div class="wrap">' +
        '<nav class="breadcrumbs" aria-label="Breadcrumb"><a href="' + href("") + '">Chapters</a><span aria-hidden="true">/</span><span>Mock exam</span></nav>' +
        '<header class="page-head"><p class="eyebrow">Mock exam</p><h1 class="page-title">Sit a shuffled practice paper</h1>' +
          '<p class="page-lede">A real-exam-style paper mixing chapters and topics from the whole bank: sections by marks with internal choice, a timer, and a printable A4 practice sheet with a separate answer key. Every shuffle is new; the paper code reproduces it exactly.</p></header>' +
        examConfigForm(config);

    if (!paper || !paper.printedCount) {
      if (config.seed) {
        html += '<div class="notice">No questions are available for that selection — pick more chapters.</div>';
      } else {
        html +=
          '<div class="about-grid">' +
            '<section class="about-card"><h2>How it works</h2><ul>' +
              spec.howItWorks(DATA.chapters.length) +
              "<li>Set the maximum marks and time limit, then generate. “New shuffle” deals a fresh paper from the same settings.</li>" +
            "</ul></section>" +
            '<section class="about-card"><h2>Practice sheet feature</h2><ul>' +
              "<li><strong>Practice sheet:</strong> A4 paper with writing space, answers hidden — print it or save as PDF and attempt it like an exam.</li>" +
              "<li><strong>Answer key:</strong> separate sheet with model answers for every printed question, including the choice questions.</li>" +
              "<li>On screen, attempt first and reveal each model answer only when ready.</li>" +
            "</ul></section>" +
          "</div>";
      }
      html += "</div>";
      main.innerHTML = html;
      setTitle("Mock exam");
      bindExamForm();
      return;
    }

    examTimer.total = config.time * 60;
    examTimer.remaining = examTimer.total;

    var summary =
      '<span class="chip">' + esc(presetLabel(config)) + "</span>" +
      '<span class="chip">' + plural(paper.printedCount, "question") + " printed</span>" +
      '<span class="chip">Maximum ' + paper.totalMarks + " marks</span>" +
      '<span class="chip">' + timeLabel(config.time) + "</span>" +
      '<span class="chip">Code: ' + esc(config.seed) + "</span>";

    var sectionsHtml = paper.sections.map(function (sec) {
      var info = sectionMarksInfo(sec);
      var cards = sec.questions.map(function (item) {
        return questionCard(item.q, null, { index: item.number, exam: true });
      }).join("");
      return (
        '<section class="exam-section">' +
          "<h2>" + esc(sec.title) + " · " + esc(info.each) + "</h2>" +
          '<p class="exam-choice">' + esc(examChoiceLine(sec)) + "</p>" +
          '<div class="q-list">' + cards + "</div>" +
        "</section>"
      );
    }).join("");

    html +=
      '<div class="exam-toolbar">' +
        '<div class="exam-summary">' + summary + "</div>" +
        '<div class="chapter-actions">' +
          '<button class="btn" type="button" data-action="exam-reshuffle">' + icon("shuffle") + " New shuffle</button>" +
          '<a class="btn" href="' + href("exam/print?" + baseQuery) + '">' + icon("print") + " Practice sheet</a>" +
          '<a class="btn" href="' + href("exam/print/key?" + baseQuery) + '">Answer key</a>' +
          '<button class="btn" type="button" data-action="show-all">Show all answers</button>' +
          '<button class="btn" type="button" data-action="hide-all">Hide all answers</button>' +
          '<button class="btn" type="button" data-action="exam-edit">Change settings</button>' +
        "</div>" +
      "</div>" +
      '<div class="exam-timer">' +
        icon("clock") +
        '<span class="timer-clock" id="exam-timer-clock">' + formatClock(examTimer.remaining) + "</span>" +
        '<button class="btn" type="button" data-action="timer-toggle"><span>Start</span></button>' +
        '<button class="btn" type="button" data-action="timer-reset">Reset</button>' +
        '<span class="hint">Study aid — the timer resets if you leave this page.</span>' +
      "</div>" +
      (paper.totalMarks < config.total
        ? '<div class="notice">The selected chapters hold only ' + paper.totalMarks + " marks of questions, so this paper carries " + paper.totalMarks + " marks instead of " + config.total + ".</div>"
        : "") +
      '<div class="exam-instructions"><strong>Instructions</strong><ul>' +
        "<li>Section A is compulsory. Sections with internal choice say “answer any N” — attempt only N of the printed questions.</li>" +
        "<li>Maximum marks: " + paper.totalMarks + " · Time: " + timeLabel(config.time) + ".</li>" +
        "<li>Attempt on paper first; reveal a model answer only after trying the question.</li>" +
      "</ul><p class=\"small\" style=\"margin:8px 0 0\">" + esc(spec.convention) + "</p></div>" +
      sectionsHtml +
      "</div>";

    main.innerHTML = html;
    setTitle("Mock exam · " + presetLabel(config));
    bindExamForm();
    updateTimerDisplay();
  }

  function bindExamForm() {
    var form = main.querySelector("[data-exam-form]");
    if (!form) return;
    var spec = currentExamSpec();
    var presetSelect = form.querySelector('[name="preset"]');
    var boxes = form.querySelectorAll('input[name="ch"]');
    function syncBoxes() {
      var preset = presetSelect.value;
      var list = preset === "custom" ? null : spec.presets[preset].chapters;
      Array.prototype.forEach.call(boxes, function (box) {
        if (list) box.checked = list.indexOf(parseInt(box.value, 10)) !== -1;
        box.disabled = preset !== "custom";
      });
    }
    presetSelect.addEventListener("change", syncBoxes);
    syncBoxes();
    form.addEventListener("submit", function (event) {
      event.preventDefault();
      var preset = presetSelect.value;
      var chapters = [];
      Array.prototype.forEach.call(boxes, function (box) {
        if (box.checked) chapters.push(parseInt(box.value, 10));
      });
      var typedSeed = (form.querySelector('[name="seed"]').value || "").trim();
      var config = {
        preset: preset,
        chapters: preset === "custom" ? chapters : spec.presets[preset].chapters.slice(),
        total: parseInt(form.querySelector('[name="total"]').value, 10) || spec.defaultTotal,
        time: parseInt(form.querySelector('[name="time"]').value, 10) || spec.defaultTime,
        seed: typedSeed || newSeed()
      };
      if (!config.chapters.length) config.chapters = spec.presets.annual.chapters.slice();
      navigate(href("exam") + "?" + examQuery(config, true));
    });
  }

  /* ----- exam print sheets ----- */

  function renderExamPrint(params, withAnswers) {
    if (!DATA) return renderNoData();
    var spec = currentExamSpec();
    var config = examConfig(params);
    if (!config.seed) {
      main.innerHTML =
        '<div class="wrap"><div class="empty"><h2>No paper to print yet</h2>' +
          "<p>Generate a mock exam first, then open its practice sheet or answer key.</p>" +
          '<p><a class="btn" href="' + href("exam") + '">Go to the mock exam</a></p></div></div>';
      setTitle("Mock exam print");
      return;
    }
    var paper = buildPaper(config);
    if (!paper.printedCount) return renderNotFound();
    var baseQuery = examQuery(config, true);

    var sectionsHtml = paper.sections.map(function (sec) {
      var info = sectionMarksInfo(sec);
      var items = sec.questions.map(function (item) {
        var q = item.q;
        var marks = q.marksLabel ? '<span class="q-marks">' + esc(q.marksLabel) + "</span>" : "";
        return (
          '<div class="sheet-q sec-' + sec.key + '">' +
            '<div class="q-line">' + marks + "<strong>" + item.number + ".</strong> " + (q.questionHtml || "") + "</div>" +
            figuresHtml(q, "question") +
            (withAnswers
              ? '<div class="sheet-answer">' +
                  '<ol class="steps">' + (q.stepsHtml || []).map(function (s) { return "<li>" + s + "</li>"; }).join("") + "</ol>" +
                  figuresHtml(q, "answer") +
                  (q.finalAnswerHtml ? '<div class="final-answer"><span class="label">Final answer</span>' + q.finalAnswerHtml + "</div>" : "") +
                "</div>"
              : "") +
          "</div>"
        );
      }).join("");
      return (
        '<h2 class="sheet-section">' + esc(sec.title) + " · " + esc(info.each) + "</h2>" +
        '<p class="sheet-choice">' + esc(examChoiceLine(sec)) + "</p>" +
        items
      );
    }).join("");

    main.innerHTML =
      '<div class="wrap print-view">' +
        '<div class="print-toolbar">' +
          '<div><strong>' + (withAnswers ? "Answer key" : "Practice sheet") + " · Mock exam · " + esc(presetLabel(config)) + "</strong>" +
            "<p>Use your browser’s print dialog to save as PDF or print on A4. Paper code: " + esc(config.seed) + "</p></div>" +
          '<div class="chapter-actions">' +
            '<button class="btn btn-primary" type="button" data-action="print">' + icon("print") + " Print now</button>" +
            '<a class="btn" href="' + href("exam?" + baseQuery) + '">' + icon("back") + " Back to paper</a>" +
            '<a class="btn" href="' + href("exam/print" + (withAnswers ? "" : "/key") + "?" + baseQuery) + '">' +
              (withAnswers ? "Practice sheet" : "Answer key") + "</a>" +
          "</div>" +
        "</div>" +
        '<div class="paper-sheet exam-sheet' + (withAnswers ? " answers-page" : " practice-sheet") + '">' +
          "<h1>PYQ Lab · Mock Exam</h1>" +
          '<p class="sheet-sub">' + esc(SUBJECT.sheetSubPrefix) + " · " + esc(presetLabel(config)) + " practice paper · mixed chapters and topics</p>" +
          '<div class="sheet-meta"><span>Maximum marks: ' + paper.totalMarks + "</span>" +
            "<span>Time: " + timeLabel(config.time) + "</span>" +
            "<span>" + (withAnswers ? "Answer key · code " + esc(config.seed) : "Name / date: ______________________") + "</span></div>" +
          '<p class="sheet-instructions">Section A is compulsory. In sections with internal choice, answer any N of the printed questions. ' +
            (withAnswers ? "Answers are given for every printed question, including the choice questions." : "Attempt all answers on paper; the answer key is a separate sheet.") + "</p>" +
          sectionsHtml +
          '<div class="sheet-footer">' + esc(SUBJECT.sheetFooter) + "<br>" +
            esc(spec.convention) + " · Paper code: " + esc(config.seed) + "</div>" +
        "</div>" +
      "</div>";

    setTitle((withAnswers ? "Answer key" : "Practice sheet") + " · Mock exam");
  }

  /* ---------------- about ---------------- */

  function creatorAboutCard() {
    return (
      '<section class="about-card about-card-wide"><h2>Credits &amp; repository</h2>' +
        "<p>Created by <strong>Ashmil P</strong> " +
        '(Instagram: <a href="https://www.instagram.com/4_shmil/" target="_blank" rel="noopener noreferrer">@4_shmil</a>). ' +
        'Source code and study-bank build scripts are on GitHub at ' +
        '<a href="https://github.com/ashmilgit15/pyqlab" target="_blank" rel="noopener noreferrer">github.com/ashmilgit15/pyqlab</a>.</p>' +
        '<p class="small">Site code licensed under the MIT License. Questions, compilations, and answer keys remain credited to HSSLIVE and their respective compilers for personal study use.</p>' +
      "</section>"
    );
  }

  function renderAbout() {
    if (SUBJECT.key === "chem") {
      main.innerHTML =
        '<div class="wrap">' +
          '<nav class="breadcrumbs" aria-label="Breadcrumb"><a href="' + href("") + '">Chapters</a><span aria-hidden="true">/</span><span>About</span></nav>' +
          '<header class="page-head"><p class="eyebrow">About</p><h1 class="page-title">Sources, method and corrections</h1>' +
            '<p class="page-lede">This section is a study tool built from HSSLIVE previous-year question compilations and answer keys for Kerala State Board +1 Chemistry (units 1–7). It is not a substitute for the textbook or your teacher.</p></header>' +
          '<div class="about-grid">' +
            '<section class="about-card"><h2>Sources</h2>' +
              "<ul>" +
                "<li><strong>Kerala +1 Chemistry Previous Questions &amp; Answer Keys (2008–2025).</strong> Unit-wise previous-year question compilations and published answer keys for Units 1–7 (Some Basic Concepts of Chemistry through Redox Reactions), prepared by Anil Kumar K L (PHSS Vandiperiyar, Idukki) and distributed via HSSLive.</li>" +
                "<li><strong>Scope note.</strong> Only Units 1–7 are covered here; the remaining organic chemistry units are not included in this bank.</li>" +
              "</ul>" +
              '<p class="small">Source PDFs carry HSSLIVE attribution and are credited to Anil Kumar K L and HSSLIVE. This site is for personal study use and is not affiliated with HSSLIVE.</p>' +
            "</section>" +
            '<section class="about-card"><h2>How solutions were prepared</h2>' +
              "<ul>" +
                "<li>Questions are curated from the unit-wise PYQ PDFs (one card per sub-part), grouped by exam year, and mapped to NCERT/SCERT +1 Chemistry syllabus topics.</li>" +
                "<li>Solutions follow the published HSSLive answer keys prepared by Anil Kumar K L, with every numerical calculation independently recomputed and verified.</li>" +
                "<li>Where a printed key covers multiple sub-parts together or omits a part, the missing solution is authored by PYQ Lab, cross-checked against the NCERT/SCERT textbook, and badged on each card.</li>" +
              "</ul>" +
            "</section>" +
            '<section class="about-card"><h2>Limits to keep in mind</h2>' +
              "<ul>" +
                "<li>Coverage stops at Unit 7 (Redox Reactions); the organic chemistry units are not covered.</li>" +
                "<li>Exam tags and printed marks reflect only what appears in the source PYQ PDFs; no exam years or marks have been invented.</li>" +
                "<li>The mock-exam section deals shuffled practice papers from this same bank (Sections A–D, 1–4 marks; fractional-mark and unprinted-mark questions are excluded). These papers are study aids, not official board papers.</li>" +
              "</ul>" +
            "</section>" +
            '<section class="about-card"><h2>Corrections</h2>' +
              "<p>Every substantive correction to a published answer key and every PYQ Lab-authored solution is logged in <code>CONTENT-NOTES-CHEM.md</code> in the project folder, with the source page and verification notes. If you spot a chemistry error, treat the NCERT/SCERT textbook as the authority and note it for the next update.</p>" +
              '<p class="small">Built as a static, offline site: no tracking, no accounts, no network requests.</p>' +
            "</section>" +
            creatorAboutCard() +
          "</div>" +
        "</div>";
      setTitle("About");
      return;
    }

    if (SUBJECT.key === "maths") {
      main.innerHTML =
        '<div class="wrap">' +
          '<nav class="breadcrumbs" aria-label="Breadcrumb"><a href="' + href("") + '">Chapters</a><span aria-hidden="true">/</span><span>About</span></nav>' +
          '<header class="page-head"><p class="eyebrow">About</p><h1 class="page-title">Sources, method and corrections</h1>' +
            '<p class="page-lede">This section is a study tool built from HSSLIVE previous-year question compilations and answer keys for Kerala State Board +1 Mathematics. It is not a substitute for the textbook or your teacher.</p></header>' +
          '<div class="about-grid">' +
            '<section class="about-card"><h2>Sources</h2>' +
              "<ul>" +
                "<li><strong>Kerala +1 Mathematics Previous Questions (2008–2026).</strong> Chapter-wise previous-year question compilations for Chapters 1–12 (Sets through Limits and Derivatives), prepared by Remesh Chennessery and distributed via HSSLive.</li>" +
                "<li><strong>Chapter-wise Answer Keys.</strong> Published HSSLive answer keys prepared by Remesh Chennessery for Chapters 1–4, 6, and 10–12 (for covered years).</li>" +
              "</ul>" +
              '<p class="small">Source PDFs carry HSSLIVE attribution and are credited to Remesh Chennessery and HSSLIVE. This site is for personal study use and is not affiliated with HSSLIVE.</p>' +
            "</section>" +
            '<section class="about-card"><h2>How solutions were prepared</h2>' +
              "<ul>" +
                "<li>Questions are curated from the chapter-wise PYQ PDFs, grouped by exam year, and mapped to NCERT/SCERT +1 Mathematics syllabus topics.</li>" +
                "<li>Deleted-syllabus questions marked in the source PDFs are excluded.</li>" +
                "<li>Where HSSLive publishes an answer key, solutions follow the key with intermediate steps completed and checked independently.</li>" +
                "<li>For chapters and years where HSSLive publishes no key (including Linear Inequalities, Binomial Theorem, Sequences and Series, and Straight Lines), solutions are authored by PYQ Lab, cross-checked against the NCERT/SCERT textbook, and badged on each card.</li>" +
              "</ul>" +
            "</section>" +
            '<section class="about-card"><h2>Limits to keep in mind</h2>' +
              "<ul>" +
                "<li>Exam tags and printed marks reflect only what appears in the source PYQ PDFs; no exam years or marks have been invented.</li>" +
                "<li>Authored solutions for keyless chapters and years are study aids — treat the NCERT/SCERT +1 Mathematics textbook and your teacher as the final authority.</li>" +
                "<li>Mock exam paper generation for +1 Mathematics is deferred for a future update.</li>" +
              "</ul>" +
            "</section>" +
            '<section class="about-card"><h2>Corrections</h2>' +
              "<p>Every substantive correction to a published answer key and every PYQ Lab-authored solution is logged in <code>CONTENT-NOTES-MATHS.md</code> in the project folder, with the source page and verification notes. If you spot a mathematical error, treat the textbook as the authority and note it for the next update.</p>" +
              '<p class="small">Built as a static, offline site: no tracking, no accounts, no network requests.</p>' +
            "</section>" +
            creatorAboutCard() +
          "</div>" +
        "</div>";
      setTitle("About");
      return;
    }

    main.innerHTML =
      '<div class="wrap">' +
        '<nav class="breadcrumbs" aria-label="Breadcrumb"><a href="' + href("") + '">Chapters</a><span aria-hidden="true">/</span><span>About</span></nav>' +
        '<header class="page-head"><p class="eyebrow">About</p><h1 class="page-title">Sources, method and corrections</h1>' +
          '<p class="page-lede">This section is a study tool built from HSSLIVE previous-year question compilations, session papers and answer keys for Kerala State Board +1 Physics. It is not a substitute for the textbook or your teacher.</p></header>' +
        '<div class="about-grid">' +
          '<section class="about-card"><h2>Sources</h2>' +
            "<ul>" +
              "<li><strong>Chapters 1–10 — All-years PYQ bank (2009–2026).</strong> Built from Kerala +1 Physics previous-year question compilations and March/Model/SAY session papers &amp; answer keys distributed via HSSLive, drawing on resources compiled by <strong>Aneesh G</strong> (2009–2020), <strong>Saju K. John</strong> (2009–2016), <strong>Kamil Katil Veetil</strong> (2020–2026), <strong>APT Kozhikode / SUMITH P</strong> (2021–2025 solved compilation &amp; 2026 numericals), and <strong>HSPTA Malappuram</strong> (solved question bank).</li>" +
              "<li><strong>Chapters 11–14 — Curated six-paper selection (2018, 2019, 2020, 2022, 2023, 2025).</strong> Kept on the curated repeated-question selection pairing the topic list compiled by <strong>Muhammed Siyad MP</strong> (GHSS Chundambatta) with solved questions from the HSSLive / APT Kozhikode compilation; individual cards carry printed exam tags, mostly 2021–2025, and some are undated.</li>" +
            "</ul>" +
            '<p class="small">Source PDFs carry HSSLIVE attribution and are credited to their respective compilers and HSSLIVE. This site is for personal study use and is not affiliated with HSSLIVE.</p>' +
          "</section>" +
          '<section class="about-card"><h2>How solutions were prepared</h2>' +
            "<ul>" +
              "<li>In Chapters 1–10, questions are split into one card per sub-part, grouped by exam year, and tagged to NCERT/SCERT +1 Physics syllabus topics.</li>" +
              "<li>Printed marks and exam tags reflect only what appears in the source papers and compilations; questions without printed marks show &ldquo;Marks unprinted&rdquo; rather than invented marks.</li>" +
              "<li>Solutions follow published HSSLive answer keys and solved compilations with steps completed and numericals recomputed independently; where no published key is available, solutions are authored by PYQ Lab, cross-checked against the NCERT/SCERT textbook, and badged on each card.</li>" +
              "<li>The mock-exam section deals shuffled practice papers from this bank (Sections A–E, 1–5 marks); these papers are study aids, not official board papers.</li>" +
            "</ul>" +
          "</section>" +
          '<section class="about-card"><h2>Limits to keep in mind</h2>' +
            "<ul>" +
              "<li><strong>Hybrid coverage:</strong> Chapters 1–10 form the all-years PYQ bank (2009–2026), while Chapters 11–14 remain a curated six-paper selection (2018, 2019, 2020, 2022, 2023, 2025), so Chapters 11–14 have fewer questions; individual cards carry printed exam tags, mostly 2021–2025, and some are undated.</li>" +
              "<li>Exam tags and printed marks reflect only what appears in the source PDFs; no exam years or marks have been invented.</li>" +
              "<li>Deleted-syllabus questions (Physical World, rolling motion, parallax, geostationary/polar satellites, detergents) are excluded.</li>" +
              "<li>Authored solutions for uncovered papers or parts are study aids — treat the NCERT/SCERT +1 Physics textbook and your teacher as the final authority.</li>" +
            "</ul>" +
          "</section>" +
          '<section class="about-card"><h2>Corrections</h2>' +
            "<p>Substantive corrections to source answers and PYQ Lab-authored solutions are logged in <code>CONTENT-NOTES.md</code> and <code>CONTENT-NOTES-PHYSICS.md</code> in the project folder, with the source page and reason. If you spot a physics error, treat the NCERT/SCERT textbook as the authority and note it for the next update.</p>" +
            '<p class="small">Built as a static, offline site: no tracking, no accounts, no network requests.</p>' +
          "</section>" +
          creatorAboutCard() +
        "</div>" +
      "</div>";
    setTitle("About");
  }

  /* ---------------- fallbacks ---------------- */

  function renderNoData() {
    if (SUBJECT.key === "chem" || SUBJECT.key === "maths") {
      var label = SUBJECT.key === "chem" ? "+1 Chemistry" : "+1 Mathematics";
      var cmdSubject = SUBJECT.key === "chem" ? "chemistry" : "maths";
      main.innerHTML =
        '<div class="wrap"><div class="empty"><h2>The ' + label + ' question data is not built yet</h2>' +
          "<p>Run the " + cmdSubject + " build from the project folder to generate <code>" + esc(SUBJECT.dataFile) + "</code>.</p>" +
          '<p><a class="btn btn-primary" href="#/">Switch to +1 Physics</a> ' +
          '<a class="btn" href="' + href("about") + '">About ' + label + '</a></p></div></div>';
      setTitle(label);
      return;
    }
    main.innerHTML =
      '<div class="wrap"><div class="empty"><h2>The question data is not built yet</h2>' +
        "<p>Run <code>python tools/build.py</code> from the project folder to generate <code>data/questlab-data.js</code>.</p>" +
        '<p><a class="btn" href="' + href("about") + '">About this project</a></p></div></div>';
    document.title = "PYQ Lab";
  }

  function renderExamDeferred() {
    var subjLabel = SUBJECT.key === "chem" ? "+1 Chemistry" : "+1 Mathematics";
    main.innerHTML =
      '<div class="wrap">' +
        '<nav class="breadcrumbs" aria-label="Breadcrumb"><a href="' + href("") + '">Chapters</a><span aria-hidden="true">/</span><span>Mock exam</span></nav>' +
        '<div class="empty"><h2>' + subjLabel + ' mock exam is coming soon</h2>' +
          "<p>Mock paper generation is currently available for +1 Physics and is planned for " + subjLabel + " in a future update.</p>" +
          '<p><a class="btn btn-primary" href="' + href("") + '">Browse ' + subjLabel + ' chapters</a> ' +
          '<a class="btn" href="#/exam">Open +1 Physics mock exam</a></p></div>' +
      "</div>";
    setTitle("Mock exam");
  }

  function renderNotFound() {
    main.innerHTML =
      '<div class="wrap"><div class="empty"><h2>Page not found</h2>' +
        "<p>That chapter or route does not exist.</p>" +
        '<p><a class="btn" href="' + href("") + '">Back to chapters</a></p></div></div>';
    document.title = "Not found · PYQ Lab";
  }

  /* ---------------- reveal actions ---------------- */

  function toggleAnswer(button) {
    var panel = document.getElementById(button.getAttribute("data-target"));
    if (!panel) return;
    var open = panel.hasAttribute("hidden");
    if (open) {
      panel.removeAttribute("hidden");
      button.setAttribute("aria-expanded", "true");
      button.querySelector("span").textContent = "Hide solution";
    } else {
      panel.setAttribute("hidden", "");
      button.setAttribute("aria-expanded", "false");
      button.querySelector("span").textContent = "Show solution";
    }
  }

  function setAllAnswers(open) {
    Array.prototype.forEach.call(main.querySelectorAll(".answer"), function (panel) {
      if (open) panel.removeAttribute("hidden");
      else panel.setAttribute("hidden", "");
    });
    Array.prototype.forEach.call(main.querySelectorAll('[data-action="toggle-answer"]'), function (button) {
      button.setAttribute("aria-expanded", open ? "true" : "false");
      var span = button.querySelector("span");
      if (span) span.textContent = open ? "Hide solution" : "Show solution";
    });
  }

  document.addEventListener("click", function (event) {
    var actionEl = event.target.closest("[data-action]");
    if (!actionEl) return;
    var action = actionEl.getAttribute("data-action");
    if (action === "toggle-answer") {
      toggleAnswer(actionEl);
    } else if (action === "show-all") {
      setAllAnswers(true);
    } else if (action === "hide-all") {
      setAllAnswers(false);
    } else if (action === "print") {
      window.print();
    } else if (action === "exam-reshuffle") {
      var cfg = examConfig(parseHash().params);
      cfg.seed = newSeed();
      navigate(href("exam") + "?" + examQuery(cfg, true));
    } else if (action === "exam-edit") {
      var details = main.querySelector(".exam-config");
      if (details) {
        details.open = true;
        details.scrollIntoView({ block: "start", behavior: "smooth" });
      }
    } else if (action === "timer-toggle") {
      if (examTimer.running) { stopExamTimer(); updateTimerDisplay(); }
      else startExamTimer();
    } else if (action === "timer-reset") {
      stopExamTimer();
      examTimer.remaining = examTimer.total;
      updateTimerDisplay();
    } else if (action === "focus-search") {
      var homeInput = document.getElementById("home-q");
      if (homeInput) {
        homeInput.focus();
      } else {
        searchFocusPending = true;
        navigate(href("search"));
      }
    }
  });

  /* ---------------- analytics ---------------- */

  var lastTrackedUrl = null;
  var lastTrackedSearchUrl = null;

  function currentPagePath() {
    return location.pathname + location.search + location.hash;
  }

  function syncTagLocation() {
    if (typeof window.gtag !== "function") return;
    window.gtag("set", {
      page_location: location.href,
      page_path: currentPagePath(),
      page_title: document.title
    });
  }

  function trackRouteAnalytics(parsed, segs, isInitial) {
    if (typeof window.gtag !== "function") return;
    var url = location.href;
    if (isInitial) {
      lastTrackedUrl = url;
      syncTagLocation();
    } else if (url !== lastTrackedUrl) {
      lastTrackedUrl = url;
      syncTagLocation();
      window.gtag("event", "page_view", {
        page_location: url,
        page_path: currentPagePath(),
        page_title: document.title
      });
    }

    if (segs[0] === "search" && url !== lastTrackedSearchUrl) {
      var q = (parsed.params.get("q") || "").trim();
      if (q) {
        lastTrackedSearchUrl = url;
        window.gtag("event", "view_search_results", {
          search_term: q,
          subject: SUBJECT.key
        });
      }
    }
  }

  /* ---------------- router ---------------- */

  function dispatchRoute(parsed, segs) {
    if (!segs.length) {
      renderHome();
      return;
    }

    if (segs[0] === "about") {
      renderAbout();
      return;
    }

    if (segs[0] === "exam") {
      if (!SUBJECT.examEnabled) {
        renderExamDeferred();
        return;
      }
      if (segs[1] === "print") renderExamPrint(parsed.params, segs[2] === "key");
      else renderExam(parsed.params);
      return;
    }

    if (segs[0] === "search") {
      renderSearch(parsed.params);
      if (searchFocusPending) {
        searchFocusPending = false;
        var field = document.getElementById("search-q");
        if (field) field.focus();
      }
      return;
    }

    if (segs[0] === "chapter" && segs[1]) {
      renderChapter(segs[1], segs[3] || null);
      return;
    }

    if (segs[0] === "print" && segs[1]) {
      renderPrint(segs[1], segs[2] === "key");
      return;
    }

    renderNotFound();
  }

  function route(isInitial) {
    stopExamTimer();
    var parsed = parseHash();
    var segs = parsed.segs;

    if (segs[0] === "maths") {
      setSubject("maths");
      segs = segs.slice(1);
    } else if (segs[0] === "chem") {
      setSubject("chem");
      segs = segs.slice(1);
    } else {
      setSubject("physics");
    }

    dispatchRoute(parsed, segs);
    trackRouteAnalytics(parsed, segs, Boolean(isInitial));
  }

  window.addEventListener("hashchange", function () {
    route(false);
    if (!location.hash.includes("/q/")) window.scrollTo({ top: 0, behavior: "auto" });
  });

  route(true);
})();
