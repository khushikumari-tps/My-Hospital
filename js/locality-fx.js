/* ===================================================================
   locality-fx.js — locations/hospital-in-subuddhipur.html, and the hero
   search on locations/hospital-in-puratan-bazar.html.

   - Rails: the arrow buttons scroll a row of cards by one card, and turn
     off at either end.
   - Search: the box in the hero lists the departments, doctors and
     facilities on the page (every element with data-fx-name); choosing
     one scrolls to it.
   - Doctors: the speciality buttons show only the doctors of that
     speciality (data-fx-filter on the button, data-fx-spec on the card).
   - Ask us: the question box opens WhatsApp with the question written in.
   =================================================================== */
(function () {
    'use strict';

    /* ---------------- rails ---------------- */
    var buttons = [].slice.call(document.querySelectorAll('[data-fx-rail]'));
    var rails = {};

    buttons.forEach(function (b) {
        var id = b.getAttribute('data-fx-rail');
        var rail = document.getElementById(id);
        if (!rail) { return; }
        (rails[id] = rails[id] || { el: rail, btns: [] }).btns.push(b);
        b.addEventListener('click', function () {
            var card = rail.firstElementChild;
            var step = card ? card.getBoundingClientRect().width + 18 : rail.clientWidth * 0.8;
            rail.scrollBy({ left: step * Number(b.getAttribute('data-fx-dir')), behavior: 'smooth' });
        });
    });

    Object.keys(rails).forEach(function (id) {
        var r = rails[id];
        var update = function () {
            var max = r.el.scrollWidth - r.el.clientWidth - 2;
            r.btns.forEach(function (b) {
                var dir = Number(b.getAttribute('data-fx-dir'));
                b.disabled = dir < 0 ? r.el.scrollLeft <= 2 : r.el.scrollLeft >= max;
            });
        };
        r.el.addEventListener('scroll', update, { passive: true });
        window.addEventListener('resize', update);
        update();
    });

    /* ---------------- doctor filter ---------------- */
    var filters = [].slice.call(document.querySelectorAll('[data-fx-filter]'));
    var members = [].slice.call(document.querySelectorAll('.fx-mem[data-fx-spec]'));

    var applyFilter = function (spec) {
        filters.forEach(function (b) {
            b.setAttribute('aria-pressed', b.getAttribute('data-fx-filter') === spec ? 'true' : 'false');
        });
        members.forEach(function (m) {
            m.hidden = spec !== 'all' && m.getAttribute('data-fx-spec') !== spec;
        });
    };

    filters.forEach(function (b) {
        b.addEventListener('click', function () { applyFilter(b.getAttribute('data-fx-filter')); });
    });

    /* ---------------- search ---------------- */
    var form = document.getElementById('fxSearch');
    var input = document.getElementById('fxQ');
    var list = document.getElementById('fxQList');

    if (form && input && list) {
        var items = [].slice.call(document.querySelectorAll('[data-fx-name]')).map(function (el) {
            return { name: el.getAttribute('data-fx-name'), kind: el.getAttribute('data-fx-kind') || '', el: el };
        });

        var shown = [];
        var active = -1;

        var close = function () {
            list.hidden = true;
            input.setAttribute('aria-expanded', 'false');
            input.removeAttribute('aria-activedescendant');
            active = -1;
        };

        var go = function (it) {
            close();
            if (!it) { return; }
            if (it.href) { window.location.href = it.href; return; }
            if (it.el.hidden && filters.length) { applyFilter('all'); }
            if (it.el.getAttribute('role') === 'tab') { it.el.click(); }
            it.el.scrollIntoView({ behavior: 'smooth', block: 'center', inline: 'center' });
            it.el.classList.remove('fx-hit');
            void it.el.offsetWidth;
            it.el.classList.add('fx-hit');
        };

        var mark = function (i) {
            var opts = list.querySelectorAll('a[role="option"]');
            [].forEach.call(opts, function (o, k) { o.setAttribute('aria-selected', k === i ? 'true' : 'false'); });
            active = i;
            if (opts[i]) {
                input.setAttribute('aria-activedescendant', opts[i].id);
                opts[i].scrollIntoView({ block: 'nearest' });
            }
        };

        var render = function () {
            var term = input.value.trim().toLowerCase();
            list.innerHTML = '';
            if (!term) { close(); return; }
            var words = term.split(/\s+/);
            shown = items.filter(function (it) {
                var hay = (it.name + ' ' + it.kind).toLowerCase();
                return words.every(function (w) { return hay.indexOf(w) !== -1; });
            }).slice(0, 8);

            if (!shown.length) {
                var li = document.createElement('li');
                li.className = 'fx-search-none';
                li.innerHTML = 'Nothing on this page matches. Call <a href="tel:+919211221552">+91 9211221552</a> or see <a href="../departments.html">all departments</a>.';
                list.appendChild(li);
            }
            shown.forEach(function (it, i) {
                var li = document.createElement('li');
                var a = document.createElement('a');
                a.id = 'fxQo' + i;
                a.setAttribute('role', 'option');
                a.href = it.href || '#' + (it.el.id || '');
                a.textContent = it.name;
                var s = document.createElement('small');
                s.textContent = it.kind.split(' · ')[0];
                a.appendChild(s);
                a.addEventListener('click', function (e) { e.preventDefault(); go(it); });
                li.appendChild(a);
                list.appendChild(li);
            });
            list.hidden = false;
            input.setAttribute('aria-expanded', 'true');
            active = -1;
        };

        input.addEventListener('input', render);
        input.addEventListener('focus', function () { if (input.value.trim()) { render(); } });
        input.addEventListener('keydown', function (e) {
            if (list.hidden) { return; }
            if (e.key === 'ArrowDown') { e.preventDefault(); mark(Math.min(active + 1, shown.length - 1)); }
            else if (e.key === 'ArrowUp') { e.preventDefault(); mark(Math.max(active - 1, 0)); }
            else if (e.key === 'Escape') { close(); }
        });
        form.addEventListener('submit', function (e) {
            e.preventDefault();
            if (!input.value.trim()) { input.focus(); return; }
            render();
            go(shown[active > -1 ? active : 0]);
        });
        document.addEventListener('click', function (e) {
            if (!form.contains(e.target)) { close(); }
        });
    }

    /* ---------------- ask us ---------------- */
    var ask = document.getElementById('fxAskForm');
    if (ask) {
        ask.addEventListener('submit', function (e) {
            e.preventDefault();
            var q = document.getElementById('fxAsk');
            var text = q.value.trim();
            if (!text) { q.focus(); return; }
            var msg = 'Question for Advitya Hospital Baruipur (Subuddhipur page): ' + text;
            window.open('https://wa.me/' + ask.getAttribute('data-wa') + '?text=' + encodeURIComponent(msg), '_blank', 'noopener');
        });
    }
}());
