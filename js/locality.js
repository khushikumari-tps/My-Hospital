/* ===================================================================
   locality.js — shared by the locality landing pages
   (locations/hospital-in-<locality>.html).

   - Folds the utility bar away once the visitor starts scrolling (the
     same behaviour the other pages carry inline).
   - Starts AOS for the section entrances, with the homepage's settings.
   - Filters the cards on locations/index.html from its search box.

   The hero entrance is CSS (css/locality.css). The appointment form is
   js/appointment-form.js, shared with the hospital page.
   =================================================================== */
(function () {
    'use strict';

    var head = document.getElementById('hvHead');
    if (head) {
        var fold = function () { head.classList.toggle('is-tight', window.scrollY > 60); };
        fold();
        window.addEventListener('scroll', fold, { passive: true });
    }

    // locations/index.html: the search box filters the locality cards by name,
    // and hides a group whose cards are all filtered out.
    var q = document.getElementById('alpHubQ');
    if (q) {
        var count = document.getElementById('alpHubCount');
        var groups = [].slice.call(document.querySelectorAll('.alp-hub'));
        var filter = function () {
            var term = q.value.trim().toLowerCase();
            var shown = 0;
            groups.forEach(function (g) {
                var any = false;
                [].forEach.call(g.querySelectorAll('.co-card'), function (card) {
                    var name = (card.querySelector('h3') || card).textContent.toLowerCase();
                    var hit = !term || name.indexOf(term) !== -1;
                    card.hidden = !hit;
                    if (hit) { any = true; shown++; }
                });
                g.hidden = !any;
            });
            if (count) {
                count.textContent = !term ? '' :
                    shown ? shown + (shown === 1 ? ' area found' : ' areas found') :
                    'No area found. Call +91 9211221552 and the hospital will help.';
            }
        };
        q.addEventListener('input', filter);
        filter();
    }

    // AOS comes from a CDN: if it did not load, everything simply shows.
    if (window.AOS) {
        window.AOS.init({ once: true, offset: 100 });
    }
})();
