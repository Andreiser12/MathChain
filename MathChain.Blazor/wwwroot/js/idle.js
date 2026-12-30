// Signs the user out after the inactivity period chosen in Settings ("Sign out when inactive").
// The period is read from localStorage on every check, so a change in Settings applies at once.
// Activity in any tab of the app counts: the last activity time is shared through localStorage.
window.mcIdle = (function () {
    const KEY = "mathchain_setting_autologout";
    const LAST = "mathchain_last_activity";
    let ref = null, timer = null, lastWrite = 0;

    function mark() {
        const now = Date.now();
        if (now - lastWrite < 5000) return; // throttle writes
        lastWrite = now;
        try { localStorage.setItem(LAST, String(now)); } catch (e) { }
    }

    function check() {
        if (!ref) return;
        const minutes = parseInt(localStorage.getItem(KEY) || "0", 10);
        if (!(minutes > 0)) return;
        const last = parseInt(localStorage.getItem(LAST) || "0", 10) || Date.now();
        if (Date.now() - last >= minutes * 60000) {
            const r = ref;
            stop();
            r.invokeMethodAsync("OnIdleTimeout");
        }
    }

    function start(dotnetRef) {
        stop();
        ref = dotnetRef;
        lastWrite = 0;
        mark();
        ["pointerdown", "pointermove", "keydown", "wheel", "touchstart"].forEach(e => window.addEventListener(e, mark, { passive: true }));
        timer = setInterval(check, 15000);
    }

    function stop() {
        ref = null;
        if (timer) clearInterval(timer);
        timer = null;
        ["pointerdown", "pointermove", "keydown", "wheel", "touchstart"].forEach(e => window.removeEventListener(e, mark));
    }

    return { start, stop };
})();
