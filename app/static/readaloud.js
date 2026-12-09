/* Read-aloud for the Offline School Tutor — 100% local.
   Uses the browser's built-in SpeechSynthesis (window.speechSynthesis):
   no network, no CDN, no external service. If the browser has no voice
   for the requested language, the default voice is tried instead and the
   button never throws an error at the user.
   Language comes from <body data-lang="en|ur|sd"> (the app's current
   language); callers may pass {lang: 'ur'} to override it, e.g. for an
   Urdu lesson while the app language is English. */
(function () {
  'use strict';

  var voicesCache = [];

  function appLang() {
    var lang = document.body
      ? document.body.getAttribute('data-lang') : null;
    return (lang || 'en').toLowerCase();
  }

  /* BCP 47 tag to request. Note: no common desktop/mobile browser
     ships a Sindhi ('sd') voice, so 'sd' almost always falls back to
     the English/default voice — the button still speaks, just with the
     wrong pronunciation. That is reported honestly, never faked. */
  function langTag(code) {
    if (code === 'ur') return 'ur-PK';
    if (code === 'sd') return 'sd';
    return 'en-GB';
  }

  function loadVoices() {
    try {
      if ('speechSynthesis' in window) {
        voicesCache = window.speechSynthesis.getVoices() || [];
      }
    } catch (e) {
      voicesCache = [];
    }
  }

  /* First a voice whose language starts with the wanted code
     ('ur' matches 'ur-PK'), then any English voice, then none
     (the browser's own default is used). */
  function pickVoice(want) {
    var i, v;
    for (i = 0; i < voicesCache.length; i++) {
      v = voicesCache[i];
      if (v.lang && v.lang.toLowerCase().indexOf(want) === 0) return v;
    }
    for (i = 0; i < voicesCache.length; i++) {
      v = voicesCache[i];
      if (v.lang && v.lang.toLowerCase().indexOf('en') === 0) return v;
    }
    return null;
  }

  /* Speak text out loud. opts: {lang, rate, msgEl, onEnd}.
     Returns true when speech was started, false otherwise. Never throws. */
  function speak(text, opts) {
    opts = opts || {};
    var msgEl = opts.msgEl || null;
    function setMsg(t) {
      if (msgEl) msgEl.textContent = t;
    }
    try {
      if (!('speechSynthesis' in window)) {
        setMsg('Sorry — read-aloud is not available in this browser. '
               + 'Please read on screen.');
        return false;
      }
      var synth = window.speechSynthesis;
      synth.cancel();
      var want = (opts.lang || appLang() || 'en').toLowerCase();
      var u = new SpeechSynthesisUtterance(String(text || ''));
      var voice = pickVoice(want);
      if (voice) {
        u.voice = voice;
        u.lang = voice.lang;
      } else {
        u.lang = langTag(want);
        setMsg('No voice for this language on this device — '
               + 'trying the default voice.');
      }
      u.rate = opts.rate || 0.9;
      u.onend = function () { if (opts.onEnd) opts.onEnd(); };
      u.onerror = function () {
        setMsg('Sorry — the voice could not play. Please read on screen.');
        if (opts.onEnd) opts.onEnd();
      };
      synth.speak(u);
      return true;
    } catch (e) {
      setMsg('Sorry — read-aloud is not available right now.');
      return false;
    }
  }

  function stop() {
    try {
      if ('speechSynthesis' in window) window.speechSynthesis.cancel();
    } catch (e) { /* speaking was never started — nothing to stop */ }
  }

  /* One-click wiring for buttons that carry their text in an attribute:
     data-ost-speak="text to read" or data-ost-target="id-of-element".
     Optional: data-ost-lang="ur", data-ost-msg="id-of-message-span". */
  document.addEventListener('click', function (ev) {
    var btn = ev.target && ev.target.closest
      ? ev.target.closest('[data-ost-speak], [data-ost-target]') : null;
    if (!btn) return;
    var text = btn.getAttribute('data-ost-speak');
    if (text === null || text === undefined) {
      var el = document.getElementById(btn.getAttribute('data-ost-target'));
      text = el ? el.textContent : '';
    }
    var msgEl = null;
    var msgId = btn.getAttribute('data-ost-msg');
    if (msgId) msgEl = document.getElementById(msgId);
    speak(text, { lang: btn.getAttribute('data-ost-lang') || undefined,
                  msgEl: msgEl });
  });

  /* Voices often arrive a moment after the page opens. */
  if ('speechSynthesis' in window) {
    loadVoices();
    window.speechSynthesis.onvoiceschanged = loadVoices;
  }

  window.ostSpeak = speak;
  window.ostStop = stop;
})();
