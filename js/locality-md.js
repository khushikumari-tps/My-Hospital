/* ===================================================================
   locality-md.js — locations/hospital-in-puratan-bazar.html only.
   (The hero search is js/locality-fx.js.)

   - Search by: the Conditions / Treatments tabs.
   - Doctors: a speciality brings its consultants forward in the row and
     narrows the doctor list; Go opens the chosen doctor's profile, or the
     doctors page.
   - Directions: "From where" opens Google Maps directions from that place
     to the hospital.
   =================================================================== */
(function () {
    'use strict';

    var all = function (sel, root) { return [].slice.call((root || document).querySelectorAll(sel)); };

    /* a row of tabs: arrow keys move between them, as in a tablist */
    var tabset = function (tabs, open) {
        tabs.forEach(function (t, i) {
            t.addEventListener('click', function () { open(t); });
            t.addEventListener('keydown', function (e) {
                var k = e.key, n = tabs.length, j = -1;
                if (k === 'ArrowRight' || k === 'ArrowDown') { j = (i + 1) % n; }
                else if (k === 'ArrowLeft' || k === 'ArrowUp') { j = (i - 1 + n) % n; }
                else if (k === 'Home') { j = 0; }
                else if (k === 'End') { j = n - 1; }
                if (j > -1) { e.preventDefault(); tabs[j].focus(); open(tabs[j]); }
            });
        });
    };

    var select = function (tabs, on) {
        tabs.forEach(function (t) {
            var me = t === on;
            t.setAttribute('aria-selected', me ? 'true' : 'false');
            t.tabIndex = me ? 0 : -1;
            var p = document.getElementById(t.getAttribute('aria-controls'));
            if (p) { p.hidden = !me; }
        });
    };

    /* ---------------- search by ---------------- */
    var sb = document.querySelector('[data-md-sb]');
    if (sb) {
        var sbTabs = all('[role="tab"]', sb);
        tabset(sbTabs, function (t) { select(sbTabs, t); });
    }

    /* ---------------- doctors ---------------- */
    var find = document.getElementById('mdFind');
    var spec = document.getElementById('mdSpec');
    var doc = document.getElementById('mdDoc');
    var team = document.getElementById('mdTeam');
    if (find && spec && doc) {
        var opts = all('option[data-spec]', doc);
        spec.addEventListener('change', function () {
            var s = spec.value;
            opts.forEach(function (o) {
                var hide = !!s && o.getAttribute('data-spec') !== s;
                o.hidden = hide;
                o.disabled = hide;
            });
            if (doc.selectedOptions[0] && doc.selectedOptions[0].disabled) { doc.value = ''; }
            if (team) {
                var any = false;
                all('li', team).forEach(function (li) {
                    var on = !!s && li.getAttribute('data-spec') === s;
                    li.classList.toggle('is-on', on);
                    any = any || on;
                });
                team.classList.toggle('is-filtered', !!s && any);
            }
        });
        find.addEventListener('submit', function (e) {
            e.preventDefault();
            window.location.href = '../doctors.html' + (doc.value ? '#dr-' + doc.value : '');
        });
    }

    /* ---------------- directions ---------------- */
    var dir = document.getElementById('mdDir');
    if (dir) {
        dir.addEventListener('submit', function (e) {
            e.preventDefault();
            var from = document.getElementById('mdFrom');
            var url = 'https://www.google.com/maps/dir/?api=1&destination=' + encodeURIComponent(dir.getAttribute('data-dest'));
            if (from.value.trim()) { url += '&origin=' + encodeURIComponent(from.value.trim()); }
            window.open(url, '_blank', 'noopener');
        });
    }
}());
