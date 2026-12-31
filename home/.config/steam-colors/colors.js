// Stock Steam, Catppuccin Mocha colours. Loaded by steam-colors into Steam's own page.
// Nothing is moved or hidden: greys and blues in Steam's stylesheets are shifted in place.
(() => {
    const OPACITY = 0.94;                 // main window: 1 = solid. Same value as kitty.
    const COMPOSITED = 256;               // Steam's own flag for a see-through window

    // Steam grey brightness -> Catppuccin (crust, mantle, base, surface0..2, overlay, subtext, text)
    const GREYS = [[0, 17, 17, 27], [20, 17, 17, 27], [29, 24, 24, 37], [40, 30, 30, 46], [54, 49, 50, 68], [70, 69, 71, 90], [90, 88, 91, 112],
        [112, 127, 132, 156], [146, 166, 173, 200], [188, 186, 194, 222], [222, 205, 214, 244], [255, 205, 214, 244]];

    function shift(r, g, b, text) {
        const max = Math.max(r, g, b), min = Math.min(r, g, b), c = max - min, avg = (r + g + b) / 3;
        let hue = 0;
        if (c) hue = 60 * (max === r ? ((g - b) / c + 6) % 6 : max === g ? (b - r) / c + 2 : (r - g) / c + 4);
        const bluish = hue >= 185 && hue <= 255;
        if (c <= 14 || (bluish && (c < 48 || (max < 90 && c < 60)))) {
            const i = Math.max(1, GREYS.findIndex(s => s[0] >= avg)), a = GREYS[i - 1], z = GREYS[i], t = (avg - a[0]) / (z[0] - a[0]);
            return [1, 2, 3].map(k => Math.round(a[k] + (z[k] - a[k]) * t));
        }
        if (bluish) {                     // Steam blue -> mauve, same lightness so white labels stay readable
            const l = (max + min) / 510;
            if (l > 0.62 || (text && l > 0.3)) return [203, 166, 247];
            const s = 0.55, q = s * Math.min(l, 1 - l), f = n => { const k = (n + 267 / 30) % 12; return Math.round(255 * (l - q * Math.max(-1, Math.min(k - 3, 9 - k, 1)))); };
            return [f(0), f(8), f(4)];
        }
        return null;                      // greens, reds, yellows keep their meaning
    }

    const cache = new Map();
    const COLOR = /rgba?\(\s*(\d+),\s*(\d+),\s*(\d+)\s*(,\s*[\d.]+\s*)?\)|#([0-9a-f]{6})\b/gi;
    const TEXT = /(?:^|[\s;])(?:color|fill|stroke):\s*$/;   // words and icons get the full bright mauve
    const recolor = css => css.replace(COLOR, (all, r, g, b, a, hex, at) => {
        const text = TEXT.test(css.slice(Math.max(0, at - 10), at)), key = text + all;
        if (cache.has(key)) return cache.get(key);
        if (hex) [r, g, b] = [0, 2, 4].map(i => parseInt(hex.slice(i, i + 2), 16));
        const n = shift(+r, +g, +b, text), out = !n ? all : a ? `rgba(${n.join(", ")}${a})` : `rgb(${n.join(", ")})`;
        cache.set(key, out);
        return out;
    });

    const done = new WeakSet();
    function walk(rules) {
        for (const rule of rules) {
            if (rule.style && rule.style.length) {
                const old = rule.style.cssText, now = recolor(old);
                if (now !== old) rule.style.cssText = now;
            }
            if (rule.cssRules && rule.cssRules.length) walk(rule.cssRules);
        }
    }
    function sheets(doc) {
        for (const sheet of doc.styleSheets) {
            if (done.has(sheet)) continue;
            try { walk(sheet.cssRules); done.add(sheet); } catch { /* still loading, or a web page's own sheet */ }
        }
    }
    function adopt(win) {
        const doc = win.document;
        const run = () => { try { sheets(doc); } catch (e) { console.error("steam-colors", e); } };
        doc.addEventListener("load", e => { if (e.target.tagName === "LINK") run(); }, true);
        new win.MutationObserver(run).observe(doc, { childList: true, subtree: false });
        if (doc.head) new win.MutationObserver(run).observe(doc.head, { childList: true });
        run();
    }

    const open = window.open;
    window.open = function (url, name, ...rest) {
        const main = /^SP Desktop(_|$)/.test(name || "") && OPACITY < 1;
        if (main) url = String(url).replace(/createflags=(\d+)/, (_, f) => "createflags=" + (Number(f) | COMPOSITED));
        const win = open.call(this, url, name, ...rest);
        if (win) setTimeout(() => {      // after Steam has written the window's page
            try {
                adopt(win);
                if (main) {
                    const s = win.document.createElement("style");
                    // The empty gradient stops the browser lifting body's background out of reach of the opacity.
                    s.textContent = `html { background: linear-gradient(transparent, transparent) !important; }
                        body { opacity: ${OPACITY}; min-height: 100vh; }`;
                    win.document.head.append(s);
                }
            } catch (e) { console.error("steam-colors", e); }
        }, 0);
        return win;
    };
    adopt(window);
})();
