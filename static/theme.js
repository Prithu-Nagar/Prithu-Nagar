// Set theme before paint to avoid a flash of the wrong mode.
// Kept as a tiny separate file so the Content-Security-Policy can
// allow script-src 'self' without inline script hashes.
(function () {
    var t = localStorage.getItem('pn-theme');
    if (!t) t = window.matchMedia('(prefers-color-scheme: light)').matches ? 'light' : 'dark';
    document.documentElement.setAttribute('data-theme', t);
})();
