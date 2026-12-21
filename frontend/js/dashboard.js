/* =========================================================
   CropCare AI – dashboard.js
   1. Open / close the sidebar on mobile
   2. Show the user's name
   3. Local report store (checks saved on this device)
   4. Show recent reports and stat cards
   ========================================================= */

(function () {
  'use strict';

  // ---------- 1. Sidebar (mobile) ----------
  const sidebar = document.getElementById('sidebar');
  const toggle = document.getElementById('sidebarToggle');
  const overlay = document.getElementById('sidebarOverlay');

  function openSidebar() {
    sidebar.classList.add('open');
    overlay.hidden = false;
    toggle.setAttribute('aria-expanded', 'true');
  }

  function closeSidebar() {
    sidebar.classList.remove('open');
    overlay.hidden = true;
    toggle.setAttribute('aria-expanded', 'false');
  }

  function isSidebarOpen() {
    return sidebar.classList.contains('open');
  }

  if (sidebar && toggle && overlay) {
    toggle.addEventListener('click', function () {
      isSidebarOpen() ? closeSidebar() : openSidebar();
    });

    overlay.addEventListener('click', closeSidebar);

    // Close the sidebar when a link is tapped (mobile)
    sidebar.querySelectorAll('a').forEach(function (link) {
      link.addEventListener('click', closeSidebar);
    });

    // Escape key closes the sidebar
    document.addEventListener('keydown', function (event) {
      if (event.key === 'Escape' && isSidebarOpen()) {
        closeSidebar();
        toggle.focus();
      }
    });
  }

  // ---------- 2. User name ----------
  const savedName = localStorage.getItem('cropcareUserName');
  const userNameEl = document.getElementById('userName');
  const welcomeNameEl = document.getElementById('welcomeName');

  if (savedName) {
    if (userNameEl) userNameEl.textContent = savedName;
    if (welcomeNameEl) welcomeNameEl.textContent = savedName;
  }

  // Clear locally stored demo session data when the user logs out.
  document.querySelectorAll('.sidebar-footer a[href="login.html"]').forEach(function (link) {
    link.addEventListener('click', function () {
      localStorage.removeItem('cropcareUserName');
      sessionStorage.removeItem('cropcareResult');
    });
  });

  // ---------- 3. Local report store ----------
  // Until the MySQL history is connected, each finished diagnosis is kept
  // in this browser (localStorage). diagnosis.js adds records, history.js
  // and the dashboard read them.
  const STORE_KEY = 'cropcareHistory';
  const STORE_LIMIT = 50;

  function readStore() {
    try {
      const list = JSON.parse(localStorage.getItem(STORE_KEY));
      return Array.isArray(list) ? list : [];
    } catch (error) {
      return [];
    }
  }

  function writeStore(list) {
    try {
      localStorage.setItem(STORE_KEY, JSON.stringify(list.slice(0, STORE_LIMIT)));
    } catch (error) { /* storage full or blocked: ignore */ }
  }

  window.CropCareStore = {
    all: readStore,
    add: function (record) {
      const list = readStore();
      list.unshift(record);
      writeStore(list);
    },
    clear: function () { localStorage.removeItem(STORE_KEY); },
    formatDate: function (iso) {
      const d = new Date(iso);
      if (Number.isNaN(d.getTime())) return '--';
      return d.toLocaleDateString('en-GB', { day: '2-digit', month: 'short', year: 'numeric' });
    },
    // Opens a saved record on the result page
    open: function (record) {
      sessionStorage.setItem('cropcareResult', JSON.stringify(record.result || {}));
      window.location.href = 'result.html';
    }
  };

  // ---------- 4. Recent reports and stat cards ----------
  const reportList = document.getElementById('reportList');
  const emptyState = document.getElementById('emptyState');

  function createReportItem(record) {
    const li = document.createElement('li');
    li.className = 'report-item';

    const main = document.createElement('div');
    main.className = 'report-main';

    const title = document.createElement('strong');
    title.textContent = record.crop + ': ' + record.disease;

    const detail = document.createElement('span');
    detail.textContent = 'Predicted disease (not a guaranteed diagnosis)';

    main.appendChild(title);
    main.appendChild(detail);

    const meta = document.createElement('div');
    meta.className = 'report-meta';

    const badge = document.createElement('span');
    badge.className = 'badge-severity sev-' + String(record.severity).toLowerCase();
    badge.textContent = record.severity;

    const date = document.createElement('span');
    date.className = 'report-date';
    date.textContent = window.CropCareStore.formatDate(record.date);

    meta.appendChild(badge);
    meta.appendChild(date);

    li.appendChild(main);
    li.appendChild(meta);
    return li;
  }

  function renderStats(records) {
    const total = records.length;
    const healthy = records.filter(function (r) { return /healthy/i.test(r.disease); }).length;
    const values = { total: total, healthy: healthy, attention: total - healthy };
    document.querySelectorAll('.stat-grid [data-stat]').forEach(function (el) {
      const key = el.getAttribute('data-stat');
      if (key in values) el.textContent = String(values[key]);
    });
  }

  function renderReports() {
    // Only run on pages that have the reports list (the dashboard)
    if (!reportList || !emptyState) return;

    const records = readStore();
    renderStats(records);

    if (records.length === 0) {
      emptyState.hidden = false;
      return;
    }

    records.slice(0, 3).forEach(function (record) {
      reportList.appendChild(createReportItem(record));
    });
  }

  renderReports();

})();