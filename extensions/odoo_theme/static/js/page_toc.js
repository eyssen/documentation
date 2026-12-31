document.addEventListener('DOMContentLoaded', () => {
    const outline = document.querySelector('#o_page_toc details');
    if (!outline) return;
    const narrow = matchMedia('(max-width: 899px)');
    const adapt = () => {outline.open = !narrow.matches;};
    adapt();
    narrow.addEventListener('change', adapt);
    const links = Array.from(outline.querySelectorAll('a'));
    const sections = links.map(a => document.getElementById(decodeURIComponent(a.hash.slice(1))));
    let current, frame;
    function refresh() {
        frame = null;
        const top = document.querySelector('.o_headers').offsetHeight + 36;
        let index = 0;
        for (let i = 0; i < sections.length; i++) {
            if (sections[i] && sections[i].getBoundingClientRect().top <= top) index = i;
        }
        if (current === links[index]) return;
        current?.removeAttribute('aria-current');
        current = links[index];
        current?.setAttribute('aria-current', 'location');
        if (!narrow.matches && outline.open && current) {
            const panel = outline.parentElement;
            const {top, bottom} = current.getBoundingClientRect();
            const bounds = panel.getBoundingClientRect();
            if (top < bounds.top || bottom > bounds.bottom) {
                panel.scrollTop += top - bounds.top - panel.clientHeight / 3;
            }
        }
    }
    outline.addEventListener('click', event => {
        const link = event.target.closest('a');
        if (!link || !narrow.matches || event.ctrlKey || event.metaKey || event.shiftKey) return;
        const target = document.getElementById(decodeURIComponent(link.hash.slice(1)));
        if (!target) return;
        // Collapsing the mobile outline changes the target's position.
        outline.open = false;
        requestAnimationFrame(() => target.scrollIntoView({behavior: 'instant'}));
    });
    document.addEventListener('scroll', () => {
        if (!frame) frame = requestAnimationFrame(refresh);
    }, {passive: true});
    window.addEventListener('load', refresh);
    refresh();
});
