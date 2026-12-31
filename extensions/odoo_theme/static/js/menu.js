document.addEventListener('DOMContentLoaded', () => {
    const menu = document.getElementById('o_menu');
    const languages = document.querySelector('.o_languages');
    const tree = document.getElementById('o_main_toctree');
    const input = document.getElementById('q');
    const list = document.getElementById('ey-suggestions');
    const wrapper = document.getElementById('searchbox');
    if (!tree || !input || !list) return;

    // Share the translated Sphinx navigation with type-ahead. Keep full-text
    // search as the native GET form, including queries with no title matches.
    const normalize = value => value.normalize('NFD').replace(/[\u0300-\u036f]/g, '')
        .toLowerCase().replace(/[^a-z0-9]+/g, ' ').trim();
    const entries = new Map();
    function add(href, title, section = '') {
        if (!href || href === '#' || entries.has(href)) return;
        entries.set(href, {href, title, section, key: normalize(title), group: normalize(section)});
    }
    const suggestions = [...document.querySelectorAll('.ey-guide')];
    for (const link of suggestions) add(link.href, link.querySelector('h3').textContent);
    for (const a of tree.querySelectorAll('a[href]')) {
        const path = a.getAttribute('href');
        if (!path || path === '#') continue;
        const parent = a.parentElement.parentElement.parentElement.querySelector(':scope > a');
        add(a.href, a.textContent.trim(), parent?.textContent.trim());
        if (path.endsWith('fiscal_localizations/spain.html')) {
            add(a.href + '#veri-factu', 'VeriFactu', a.textContent.trim());
        }
    }

    // Build the tree on demand, so a first visit only lays out the article.
    function prepareTree() {
        for (const [index, sub] of [...tree.querySelectorAll('li > ul')].entries()) {
            const link = sub.previousElementSibling;
            if (!link || link.tagName !== 'A') continue;
            const row = document.createElement('div');
            row.className = 'ey-branch';
            const button = document.createElement('button');
            button.type = 'button';
            sub.id = 'ey-branch-' + index;
            button.setAttribute('aria-controls', sub.id);
            button.setAttribute('aria-label', link.textContent.trim());
            button.innerHTML = '<i class="i-chevron-right" aria-hidden="true"></i>';
            const expand = show => {
                button.setAttribute('aria-expanded', String(show));
                sub.hidden = !show;
            };
            expand(sub.parentElement.classList.contains('current') ||
                   sub.parentElement.classList.contains('toctree-l1'));
            button.addEventListener('click', () => expand(sub.hidden));
            if (link.getAttribute('href') === '#') {
                link.addEventListener('click', event => {event.preventDefault(); button.click();});
            }
            link.before(row);
            row.append(button, link);
        }
    }
    menu.querySelector('.ey-menu-home')?.addEventListener('click', () => { menu.open = false; });
    const chapter = document.querySelector('[data-ey-chapter]');
    const full = document.getElementById('ey-full');
    menu.querySelector('.ey-dismiss')?.addEventListener('click', () => {
        menu.open = false;
        menu.querySelector('summary').focus();
    });
    if (chapter && full) {
        const cards = [...chapter.querySelectorAll('.ey-topic')];
        const countries = [...chapter.querySelectorAll('.ey-places a')];
        const localItems = [...cards, ...countries];
        const empty = chapter.querySelector('.ey-no-cards');
        const places = chapter.querySelector('#ey-countries');
        const grid = chapter.querySelector('.ey-topic-grid');
        const filter = () => {
            const words = normalize(input.value).split(/\s+/);
            for (const tile of localItems) {
                const text = normalize(tile.textContent);
                tile.hidden = !words.every(word => text.includes(word));
            }
            if (places) places.hidden = countries.every(a => a.hidden);
            empty.hidden = localItems.some(a => !a.hidden);
            grid.hidden = empty.hidden && cards.every(a => a.hidden);
        };
        input.addEventListener('input', filter);
        input.addEventListener('keydown', event => {
            if (event.key === 'Escape') {
                input.value = '';
                filter();
            }
        });
        const reveal = () => {
            let id;
            try { id = decodeURIComponent(location.hash.slice(1)); } catch { return; }
            const target = document.getElementById(id);
            if (target && full.contains(target)) {
                full.open = true;
                requestAnimationFrame(() => target.scrollIntoView());
            }
        };
        document.addEventListener('click', event => {
            const link = event.target.closest('a[href^="#"]');
            if (!link) return;
            if (menu.contains(link)) {
                menu.open = false;
                input.value = '';
                filter();
            }
            if (link.hash === '#ey-full') full.open = true;
        });
        window.addEventListener('hashchange', reveal);
        reveal();
    }

    let prepared = false;
    menu.addEventListener('toggle', () => {
        if (menu.open && !tree.hidden && !prepared) {
            prepareTree();
            prepared = true;
            const activeLink = tree.querySelector('a.current');
            const panel = tree.parentElement;
            if (activeLink) panel.scrollTop = activeLink.offsetTop - panel.clientHeight / 3;
        }
    });

    let active = -1;
    function select(index) {
        active = index;
        Array.from(list.children).forEach((a, i) => a.setAttribute('aria-selected', String(i === index)));
        if (index < 0) input.removeAttribute('aria-activedescendant');
        else {
            const item = list.children[index];
            input.setAttribute('aria-activedescendant', item.id);
            item.scrollIntoView({block: 'nearest'});
        }
    }
    function hide() {
        select(-1);
        list.hidden = true;
        input.setAttribute('aria-expanded', 'false');
    }
    function complete() {
        const term = normalize(input.value);
        if (!term || chapter) return hide();
        const words = term.split(' ');
        const matches = [];
        for (const entry of entries.values()) {
            const {key, group} = entry;
            if (!words.every(word => key.includes(word) || group.includes(word))) continue;
            const score = key === term ? 0 : key.startsWith(term) ? 1 : key.includes(term) ? 2 : 3;
            matches.push({entry, score});
        }
        matches.sort((a, b) => a.score - b.score || a.entry.title.length - b.entry.title.length);
        list.replaceChildren();
        active = -1;
        input.removeAttribute('aria-activedescendant');
        if (!matches.length) return hide();
        for (const {entry} of matches.slice(0, 6)) {
            const item = document.createElement('a');
            item.id = 'ey-hit-' + list.childElementCount;
            item.href = entry.href;
            item.setAttribute('role', 'option');
            item.setAttribute('aria-selected', 'false');
            item.textContent = entry.title;
            if (entry.section) {
                const group = document.createElement('small');
                group.textContent = entry.section;
                item.append(group);
            }
            list.append(item);
        }
        list.hidden = false;
        input.setAttribute('aria-expanded', 'true');
    }
    input.addEventListener('input', complete);
    input.addEventListener('focus', complete);
    list.addEventListener('click', hide);
    input.addEventListener('keydown', event => {
        if (event.isComposing || list.hidden) return;
        if (event.key === 'ArrowDown' || event.key === 'ArrowUp') {
            event.preventDefault();
            const count = list.childElementCount;
            select(event.key === 'ArrowDown' ? (active + 1) % count :
                (active <= 0 ? count - 1 : active - 1));
        } else if (event.key === 'Enter' && active >= 0) {
            event.preventDefault();
            list.children[active].click();
        } else if (event.key === 'Escape') {
            event.preventDefault();
            hide();
        }
    });
    document.querySelector('.ey-search-link')?.addEventListener('click', event => {
        event.preventDefault();
        input.scrollIntoView({block: 'center'});
        input.focus({preventScroll: true});
    });
    const outside = event => {
        if (!menu.contains(event.target)) menu.open = false;
        if (languages && !languages.contains(event.target)) languages.open = false;
        if (!wrapper.contains(event.target)) hide();
    };
    document.addEventListener('click', outside);
    document.addEventListener('focusin', outside);
    document.addEventListener('keydown', event => {
        if (event.key !== 'Escape') return;
        for (const details of [menu, languages]) {
            if (details?.open) {
                details.open = false;
                details.querySelector('summary').focus();
            }
        }
        hide();
    });
});
