(function ($) {

    document.addEventListener('DOMContentLoaded', () => {
        // Enable fallback URLs for broken redirects from the version or language switchers.
        _prepareSwitchersFallbacks();
    });

    /**
     * Add event listeners on links in the version and language switchers.
     *
     * If a link is clicked, the user is redirected to the closest fallback URL (including the
     * original target URL) that is available.
     */
    const _prepareSwitchersFallbacks = () => {
        document.querySelectorAll('a.o_switcher_item').forEach(element => {
            // Each language has the same document routes. Keep section IDs
            // and search terms when changing language, including new tabs.
            if (element.hasAttribute('hreflang')) {
                const update = () => {
                    const url = new URL(element.href, location.href);
                    url.hash = location.hash;
                    if (location.pathname.endsWith('/search.html')) url.search = location.search;
                    element.href = url.href;
                };
                update();
                window.addEventListener('hashchange', update);
                return;
            }
            element.addEventListener('click', async event => {
                if (element.hasAttribute('href')) {
                    const targetUrl = element.getAttribute('href');
                    // Only validate absolute HTTP(S) URLs (remote/production builds).
                    // Relative paths and local file:// paths navigate directly.
                    if (targetUrl.startsWith('http://') || targetUrl.startsWith('https://')) {
                        event.preventDefault();
                        const fallbackUrls = await _generateFallbackUrls(targetUrl);
                        const fallbackUrl = await _getFirstValidUrl(fallbackUrls) ?? targetUrl;
                        window.location.href = fallbackUrl;
                    }
                }
            });
        });
    };

})();
