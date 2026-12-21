
/* =========================================================
   CropCare AI – advisory.js
   1. Show the advice from the backend (saved by diagnosis.js)
   2. Enable the Urdu audio player when the audio file exists
   3. Print / save as PDF
   ========================================================= */

(function () {
  'use strict';

  const API_BASE_URL = 'http://127.0.0.1:8000';

  let result = null;
  try {
    result = JSON.parse(sessionStorage.getItem('cropcareResult'));
  } catch (error) {
    result = null;
  }

  const audio = document.getElementById('advisoryAudio');
  const playBtn = document.getElementById('playBtn');
  const pauseBtn = document.getElementById('pauseBtn');
  const replayBtn = document.getElementById('replayBtn');
  const audioStatus = document.getElementById('audioStatus');

  // ---------- Header and advice ----------
  if (result) {
    const demoNote = document.getElementById('advisoryDemoNote');
    if (demoNote) demoNote.hidden = result.is_demo !== true;

    const cropText = result.crop ? result.crop.charAt(0).toUpperCase() + result.crop.slice(1) : '--';

    // Disease name: be honest about demo placeholders and low confidence
    let diseaseName = result.disease || '--';
    if (result.is_demo) {
      diseaseName = diseaseName + ' (demo placeholder)';
    } else if (result.low_confidence) {
      diseaseName = 'Uncertain, maybe ' + diseaseName;
    }

    document.getElementById('advisoryDisease').textContent = diseaseName;
    document.getElementById('advisoryCrop').textContent = cropText;
    document.getElementById('advisorySeverity').textContent = (result.severity || '--') + ' severity';

    const list = document.getElementById('treatmentList');
    if (list) {
      list.innerHTML = '';
      const item = document.createElement('li');
      item.className = 'advice-item';
      const adviceText = result.advice || '';
      // Urdu advice reads right to left; English advice left to right
      const urduAdvice = /[\u0600-\u06FF]/.test(adviceText);
      item.setAttribute('dir', adviceText ? (urduAdvice ? 'rtl' : 'ltr') : document.documentElement.dir);
      item.textContent = adviceText || 'No advice available for this result yet.';
      list.appendChild(item);
    }

    // Sources (shown only when the backend sends them)
    const sourcesList = document.getElementById('sourcesList');
    if (sourcesList && Array.isArray(result.sources) && result.sources.length > 0) {
      sourcesList.innerHTML = '';
      result.sources.forEach(function (source) {
        const li = document.createElement('li');
        li.className = 'advice-item';
        li.setAttribute('dir', 'ltr');
        li.textContent = typeof source === 'string'
          ? source
          : (source.title || source.name || source.source || '');
        if (li.textContent) sourcesList.appendChild(li);
      });
    }
  }

  // ---------- Urdu audio ----------
  const audioUrl = result && result.audio_file ? API_BASE_URL + result.audio_file : '';

  if (audioUrl) {
    audio.src = audioUrl;
    audioStatus.textContent = 'Urdu audio is ready. Press play to listen.';
  } else {
    [playBtn, pauseBtn, replayBtn].forEach(function (btn) {
      btn.disabled = true;
    });
    audioStatus.textContent = 'Urdu audio is not available yet. Run a diagnosis first.';
  }

  playBtn.addEventListener('click', function () {
    if (!audioUrl) return;
    audio.play().catch(function () {
      audioStatus.textContent = 'Audio could not start. Please press play again.';
    });
  });

  pauseBtn.addEventListener('click', function () {
    if (!audioUrl) return;
    audio.pause();
  });

  replayBtn.addEventListener('click', function () {
    if (!audioUrl) return;
    audio.currentTime = 0;
    audio.play().catch(function () {
      audioStatus.textContent = 'Audio could not start. Please press play again.';
    });
  });

  if (audioUrl) {
    audio.addEventListener('playing', function () { audioStatus.textContent = 'Playing...'; });
    audio.addEventListener('pause', function () { audioStatus.textContent = 'Paused.'; });
    audio.addEventListener('ended', function () { audioStatus.textContent = 'Finished. Press replay to listen again.'; });
    audio.addEventListener('error', function () { audioStatus.textContent = 'The audio file could not be loaded.'; });
  }

  // ---------- Print / save as PDF ----------
  document.getElementById('printBtn').addEventListener('click', function () {
    window.print();
  });

})();