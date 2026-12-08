const DOWNLOAD_URLS = {
    android: "https://play.google.com/store/apps/details?id=com.app.netshare",
    ios: "https://apps.apple.com/vn/app/id6758239332",
    macos: "https://apps.apple.com/vn/app/id6758239332"
};

const MACOS_DMG_URL_FILE = '/assets/downloads/macos-dmg.url';

const resolveMacosDmgUrl = (raw) => {
    const line = String(raw || '')
        .split(/\r?\n/)
        .map((entry) => entry.trim())
        .find((entry) => entry && !entry.startsWith('#'));

    if (!line) return '';
    if (/\.dmg(\?|#|$)/i.test(line)) return line;
    return `${line.replace(/\/?$/, '/')}NetShare.dmg`;
};

const DOWNLOAD_BANNER_DISMISS_KEY = 'netshare-download-banner-dismissed';

const initDownloadBanner = () => {
    const banner = document.querySelector('.download-banner');
    const heroActions = document.querySelector('.hero-actions');
    if (!banner || !heroActions) return;

    try {
        if (sessionStorage.getItem(DOWNLOAD_BANNER_DISMISS_KEY) === '1') return;
    } catch {}

    const { body } = document;
    const setVisible = (visible) => {
        banner.classList.toggle('is-visible', visible);
        body.classList.toggle('has-download-banner', visible);
    };

    const resizeObserver = new ResizeObserver(() => {
        body.style.setProperty('--download-banner-height', `${banner.offsetHeight}px`);
    });
    resizeObserver.observe(banner);

    const headerHeight = document.querySelector('header')?.offsetHeight || 0;
    const update = () => setVisible(heroActions.getBoundingClientRect().bottom < headerHeight);
    window.addEventListener('scroll', update, { passive: true });
    update();

    banner.querySelector('.download-banner-close').addEventListener('click', () => {
        window.removeEventListener('scroll', update);
        resizeObserver.disconnect();
        setVisible(false);
        try {
            sessionStorage.setItem(DOWNLOAD_BANNER_DISMISS_KEY, '1');
        } catch {}
    });
};

const initLangSwitcher = () => {
    const switcher = document.querySelector('.lang-switcher');
    if (!switcher) return;

    document.addEventListener('click', (event) => {
        if (switcher.open && !switcher.contains(event.target)) switcher.open = false;
    });
    document.addEventListener('keydown', (event) => {
        if (event.key === 'Escape' && switcher.open) {
            switcher.open = false;
            switcher.querySelector('summary').focus();
        }
    });
};

document.addEventListener('DOMContentLoaded', () => {
    const updateLinks = (platform, url) => {
        document.querySelectorAll(`.link-${platform}`).forEach((el) => {
            el.href = url;
        });
    };

    updateLinks('android', DOWNLOAD_URLS.android);
    updateLinks('ios', DOWNLOAD_URLS.ios);
    updateLinks('macos', DOWNLOAD_URLS.macos);
    updateLinks('download', DOWNLOAD_URLS.android);

    fetch(MACOS_DMG_URL_FILE, { cache: 'no-cache' })
        .then((response) => (response.ok ? response.text() : Promise.reject(response.status)))
        .then((text) => {
            const dmgUrl = resolveMacosDmgUrl(text);
            if (dmgUrl) updateLinks('macos-dmg', dmgUrl);
        })
        .catch(() => {});

    initDownloadBanner();
    initLangSwitcher();

    document.querySelectorAll('[data-youtube-id]').forEach((el) => {
        const loadPlayer = () => {
            if (el.dataset.loaded === '1') return;
            el.dataset.loaded = '1';

            const id = el.getAttribute('data-youtube-id');
            const title = el.getAttribute('data-youtube-title') || 'YouTube video';
            const iframe = document.createElement('iframe');
            iframe.src = `https://www.youtube-nocookie.com/embed/${id}?autoplay=1&playsinline=1`;
            iframe.title = title;
            iframe.allow = 'accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share';
            iframe.allowFullscreen = true;
            iframe.referrerPolicy = 'strict-origin-when-cross-origin';
            el.replaceWith(iframe);
        };

        el.addEventListener('click', loadPlayer);
        el.addEventListener('keydown', (event) => {
            if (event.key === 'Enter' || event.key === ' ') {
                event.preventDefault();
                loadPlayer();
            }
        });
    });
});

(() => {
    const GTM_ID = 'GTM-KMLT6MF7';
    let loaded = false;

    window.dataLayer = window.dataLayer || [];

    const trackDownload = (target) => {
        window.dataLayer.push({
            event: 'download_click',
            download_target: target
        });
    };

    document.addEventListener('click', (event) => {
        const el = event.target.closest('.macos-btn, .link-macos-dmg');
        if (!el) return;

        trackDownload(el.classList.contains('link-macos-dmg') ? 'macos_dmg' : 'macos_page');
    }, true);

    const loadAnalytics = () => {
        if (loaded) return;
        loaded = true;

        window.dataLayer = window.dataLayer || [];
        window.dataLayer.push({
            'gtm.start': Date.now(),
            event: 'gtm.js'
        });

        const script = document.createElement('script');
        script.async = true;
        script.src = `https://www.googletagmanager.com/gtm.js?id=${GTM_ID}`;
        document.head.appendChild(script);
    };

    const events = ['scroll', 'click', 'keydown', 'touchstart', 'pointerdown'];
    const onInteract = () => {
        events.forEach((name) => window.removeEventListener(name, onInteract));
        loadAnalytics();
    };

    events.forEach((name) => window.addEventListener(name, onInteract, { once: true, passive: true }));
    window.addEventListener('load', () => {
        setTimeout(loadAnalytics, 3500);
    });
})();
