/* ===================================================================
   locality.js — shared by the locality landing pages
   (locations/hospital-in-<locality>.html).

   - Folds the utility bar away once the visitor starts scrolling (the
     same behaviour the other pages carry inline).
   - Starts AOS for the section entrances, with the homepage's settings.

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

    // AOS comes from a CDN: if it did not load, everything simply shows.
    if (window.AOS) {
        window.AOS.init({ once: true, offset: 100 });
    }
})();
