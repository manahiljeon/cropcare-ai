/* =========================================================
   CropCare AI – i18n.js  (English / Urdu switch)

   1. Read the saved language (localStorage, default English)
   2. Set <html lang> and dir (Urdu = right to left)
   3. Translate text, placeholders and labels using js/lang-ur.js
   4. Keep translating text that other scripts add later
   5. Add the EN / اردو button to the page
   ========================================================= */

(function () {
  'use strict';

  var STORAGE_KEY = 'cropcareLang';
  var DICT = window.CROPCARE_UR || {};
  var MONTHS = window.CROPCARE_UR_MONTHS || {};
  var ATTRIBUTES = ['placeholder', 'aria-label', 'title', 'alt'];
  var SKIP_TAGS = { SCRIPT: 1, STYLE: 1, TEXTAREA: 1, CODE: 1, NOSCRIPT: 1 };

  // ---------- 1. Saved language ----------
  function getSavedLanguage() {
    try {
      return localStorage.getItem(STORAGE_KEY) === 'ur' ? 'ur' : 'en';
    } catch (error) {
      return 'en';
    }
  }

  var lang = getSavedLanguage();
  var isUrdu = lang === 'ur';

  // ---------- 2. Page direction ----------
  document.documentElement.lang = isUrdu ? 'ur' : 'en';
  document.documentElement.dir = isUrdu ? 'rtl' : 'ltr';

  // ---------- 3. Translation helpers ----------
  // Exact match from the dictionary, or null
  function lookup(core) {
    return Object.prototype.hasOwnProperty.call(DICT, core) ? DICT[core] : null;
  }

  function translateDate(text) {
    return text.replace(/\b(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\b/, function (month) {
      return MONTHS[month] || month;
    });
  }

  // Sentences that contain a number, a date or a name
  var PATTERNS = [
    [/^Date: (.+)$/, function (m) { return 'تاریخ: ' + translateDate(m[1]); }],
    [/^(\d{1,2}) (Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec) (\d{4})$/, function (m) {
      return m[1] + ' ' + (MONTHS[m[2]] || m[2]) + ' ' + m[3];
    }],
    [/^(Mild|Moderate|Severe) severity$/, function (m) { return lookup(m[1]) + ' شدت'; }],
    [/^Uncertain, maybe (.+)$/, function (m) { return 'غیر یقینی، شاید ' + (tr(m[1]) || m[1]); }],
    [/^Showing (\d+) of (\d+) reports$/, function (m) {
      return m[2] + ' میں سے ' + m[1] + ' رپورٹس دکھائی جا رہی ہیں';
    }],
    [/^This image is larger than (\d+) MB\. Please choose a smaller photo\.$/, function (m) {
      return 'یہ تصویر ' + m[1] + ' MB سے بڑی ہے۔ براہ کرم چھوٹی تصویر منتخب کریں۔';
    }],
    [/^Could not get the analysis\. Make sure the backend is running\.\s*(.*)$/, function (m) {
      return 'تجزیہ حاصل نہیں ہو سکا۔ یقینی بنائیں کہ بیک اینڈ چل رہا ہے۔ ' + m[1];
    }],
    [/^View report: (.+), (.+)$/, function (m) {
      return 'رپورٹ دیکھیں: ' + (tr(m[1]) || m[1]) + '، ' + (tr(m[2]) || m[2]);
    }],
    [/^(.+?)( \(demo placeholder\))$/, function (m) { return (tr(m[1]) || m[1]) + lookup(m[2]); }],
    [/^(Wheat|Sugarcane): (.+)$/, function (m) { return lookup(m[1]) + ': ' + (tr(m[2]) || m[2]); }],
    [/^(.+) \| CropCare AI$/, function (m) {
      var left = tr(m[1]);
      return left ? left + ' | کراپ کیئر اے آئی' : null;
    }]
  ];

  // Translate one piece of text (without surrounding spaces). Returns null if unknown.
  function tr(core) {
    var exact = lookup(core);
    if (exact !== null) return exact;

    for (var i = 0; i < PATTERNS.length; i++) {
      var match = core.match(PATTERNS[i][0]);
      if (match) {
        var result = PATTERNS[i][1](match);
        if (result) return result;
      }
    }
    return null;
  }

  // Translate text and keep the spaces before and after it
  function translateString(raw) {
    var parts = raw.match(/^(\s*)([\s\S]*?)(\s*)$/);
    var core = parts[2].replace(/\s+/g, ' ');
    if (!core) return raw;

    var translated = tr(core);
    if (translated === null) {
      // Text that starts with a space inside the dictionary, for example ' (demo placeholder)'
      var spaced = tr(parts[1] + core);
      if (spaced === null) return raw;
      return spaced + parts[3];
    }
    return parts[1] + translated + parts[3];
  }

  function translateTextNode(node) {
    var original = node.nodeValue;
    if (!original || !/[A-Za-z]/.test(original)) return;
    var translated = translateString(original);
    if (translated !== original) node.nodeValue = translated;
  }

  function translateAttribute(element, name) {
    var original = element.getAttribute(name);
    if (!original || !/[A-Za-z]/.test(original)) return;
    var translated = translateString(original);
    if (translated !== original) element.setAttribute(name, translated);
  }

  function shouldSkip(element) {
    return SKIP_TAGS[element.tagName] || element.hasAttribute('data-no-i18n');
  }

  function translateTree(node) {
    if (node.nodeType === 3) {
      translateTextNode(node);
      return;
    }
    if (node.nodeType !== 1 || shouldSkip(node)) return;

    for (var i = 0; i < ATTRIBUTES.length; i++) translateAttribute(node, ATTRIBUTES[i]);
    for (var child = node.firstChild; child; child = child.nextSibling) translateTree(child);
  }

  // Public helper for other scripts: CropCareI18n.t('English text')
  function t(text) {
    return isUrdu ? translateString(text) : text;
  }

  // ---------- 4. Language switch ----------
  function setLanguage(next) {
    try {
      localStorage.setItem(STORAGE_KEY, next);
    } catch (error) { /* storage blocked: the switch still works for this page load */ }
    window.location.reload();
  }

  window.CropCareI18n = { lang: lang, t: t, set: setLanguage };

  // ---------- 5. The EN / اردو button ----------
  function createToggle(floating) {
    var button = document.createElement('button');
    button.type = 'button';
    button.id = 'langToggle';
    button.className = 'lang-toggle' + (floating ? ' lang-toggle-float' : '');
    button.setAttribute('data-no-i18n', '');
    button.setAttribute('aria-label', isUrdu ? 'Switch to English' : 'اردو میں تبدیل کریں');
    button.innerHTML =
      '<i class="fa-solid fa-language" aria-hidden="true"></i>' +
      '<span lang="' + (isUrdu ? 'en' : 'ur') + '">' + (isUrdu ? 'English' : 'اردو') + '</span>';
    button.addEventListener('click', function () { setLanguage(isUrdu ? 'en' : 'ur'); });
    return button;
  }

  function addToggle() {
    var navbar = document.querySelector('.navbar');
    var topbar = document.querySelector('.dash-topbar');

    if (navbar) {
      navbar.appendChild(createToggle(false));
    } else if (topbar) {
      topbar.insertBefore(createToggle(false), topbar.lastElementChild);
    } else {
      document.body.appendChild(createToggle(true));
    }
  }

  // ---------- Start ----------
  addToggle();

  if (!isUrdu) return;   // English needs no translation

  translateTree(document.body);

  var title = translateString(document.title);
  if (title !== document.title) document.title = title;

  // Translate text that other scripts add later (results, messages, tables)
  var observer = new MutationObserver(function (mutations) {
    observer.disconnect();
    mutations.forEach(function (mutation) {
      if (mutation.type === 'childList') {
        mutation.addedNodes.forEach(translateTree);
      } else if (mutation.type === 'characterData') {
        translateTextNode(mutation.target);
      } else if (mutation.type === 'attributes') {
        translateAttribute(mutation.target, mutation.attributeName);
      }
    });
    startObserving();
  });

  function startObserving() {
    observer.observe(document.body, {
      childList: true,
      characterData: true,
      attributes: true,
      attributeFilter: ATTRIBUTES,
      subtree: true
    });
  }

  startObserving();

})();
