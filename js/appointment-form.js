/* Appointment and patient registration — Advitya Hospital Baruipur.
 *
 * Used on the hospital page (the form itself), and on the doctors and
 * treatment pages (for the "preferred date" pickers that hand off to it).
 *
 *  - Arriving with ?dept=, ?doctor= or ?date= in the URL, or clicking any link
 *    or date picker that carries them, fills the form in and scrolls to it.
 *  - The doctor list follows the chosen department.
 *  - A report upload is checked against the 8 MB limit before sending.
 *  - The request is posted to Netlify Forms, which files the whole enquiry —
 *    uploaded report included — and emails it to the hospital team. Where the
 *    site is not running on Netlify the post fails, and the request is handed
 *    to the visitor's mail app instead, so nothing is silently lost.
 *  - Either way the patient sees a confirmation with a reference number.
 */
(function () {
    'use strict';

    var MAX_BYTES = 8 * 1024 * 1024;
    var EMERGENCY = '+91 9211221553';
    var HOSPITAL = '+91 9211221552';

    function ready(fn) {
        if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', fn);
        else fn();
    }

    function todayISO() {
        var d = new Date();
        return new Date(d.getTime() - d.getTimezoneOffset() * 60000).toISOString().split('T')[0];
    }

    function el(tag, cls, text) {
        var n = document.createElement(tag);
        if (cls) n.className = cls;
        if (text != null) n.textContent = text;
        return n;
    }

    ready(function () {
        var iso = todayISO();
        Array.prototype.forEach.call(document.querySelectorAll('input[type="date"]'), function (i) {
            if (!i.min) i.min = iso;
        });

        var form = document.getElementById('appointmentFormBaruipur');
        if (!form) return;   // the date pickers elsewhere submit normally to the hospital page

        /* Arriving on #appointment (the "Book at Baruipur" links): the hash
           jump happens before the photographs above the form have a height,
           so the page keeps growing under the anchor and the visitor lands
           short of the form — measured 668px short, on the band above it.
           The target is therefore re-aligned as the page settles, and the
           retries stop the moment the visitor scrolls for themselves. */
        if (location.hash === '#appointment') {
            (function alignToForm() {
                var anchor = document.getElementById('appointment');
                if (!anchor) return;
                var owned = true;

                function release() { owned = false; }
                ['wheel', 'touchstart', 'keydown', 'mousedown'].forEach(function (ev) {
                    window.addEventListener(ev, release, { passive: true, once: true });
                });

                function align() {
                    if (!owned) return;
                    // 'auto', not the page's smooth default: this is an arrival,
                    // not a click, and each retry would otherwise restart an
                    // animation the last one had not finished
                    anchor.scrollIntoView({ block: 'start', behavior: 'auto' });
                }

                align();
                [120, 350, 700, 1200, 1800].forEach(function (ms) { setTimeout(align, ms); });
                window.addEventListener('load', align);

                // any image above the form that finishes late moves it again
                Array.prototype.forEach.call(document.images, function (img) {
                    if (!img.complete) img.addEventListener('load', align, { once: true });
                });

                /* The page keeps growing for a while after load — late images,
                   the carousel sizing itself, webfonts reflowing text — and
                   each of those moves the form further down. Follow the page
                   height rather than guessing at delays, and let go after five
                   seconds so nothing fights a visitor who stayed put. */
                if (window.ResizeObserver) {
                    var ro = new ResizeObserver(function () {
                        if (!owned) { ro.disconnect(); return; }
                        align();
                    });
                    ro.observe(document.documentElement);
                    setTimeout(function () { ro.disconnect(); owned = false; }, 5000);
                }
            }());
        }

        var dept = form.querySelector('[name="department"]');
        /* The hospital page lists its doctors in a drop-down. A shorter form
           (the locality pages) carries the doctor in a hidden field instead,
           filled by the doctors' "Book" buttons and shown in #bpDocNote. */
        var doctorField = form.querySelector('[name="doctor"]');
        var doctor = doctorField && doctorField.tagName === 'SELECT' ? doctorField : null;
        var docNote = document.getElementById('bpDocNote');
        var date = form.querySelector('[name="date"]');
        var file = form.querySelector('[name="report"]');
        var hint = document.getElementById('bpDocHint');
        var err = document.getElementById('bpFormErr');

        function setSelect(sel, value) {
            if (!sel || !value) return false;
            var want = String(value).trim().toLowerCase();
            for (var i = 0; i < sel.options.length; i++) {
                if (sel.options[i].value.toLowerCase() === want) {
                    sel.selectedIndex = i;
                    return true;
                }
            }
            return false;
        }

        // Only doctors who work in the chosen department stay selectable.
        function filterDoctors() {
            if (!dept || !doctor) return;
            var d = dept.value, matches = 0;
            Array.prototype.forEach.call(doctor.options, function (o) {
                if (!o.value) return;   // "No preference" always stays
                var depts = (o.getAttribute('data-depts') || '').split('|');
                var ok = !d || depts.indexOf(d) !== -1;
                o.hidden = !ok;
                o.disabled = !ok;
                if (ok) matches++;
            });
            if (doctor.selectedOptions[0] && doctor.selectedOptions[0].disabled) doctor.value = '';
            if (hint) hint.hidden = !(d && matches === 0);
        }

        function deptFromDoctor() {
            if (!dept || !doctor || dept.value) return;
            var o = doctor.selectedOptions[0];
            var first = o && (o.getAttribute('data-depts') || '').split('|')[0];
            if (first) setSelect(dept, first);
        }

        function noteDoctor(name) {
            if (!doctorField || doctor) return;
            doctorField.value = name || '';
            if (!docNote) return;
            var b = docNote.querySelector('b');
            if (b) b.textContent = name || '';
            docNote.hidden = !name;
        }

        function prefill(p, scroll) {
            if (p.dept) setSelect(dept, p.dept);
            filterDoctors();
            if (p.doctor && setSelect(doctor, p.doctor)) deptFromDoctor();
            filterDoctors();
            noteDoctor(p.doctor);
            if (p.date && date && p.date >= iso) date.value = p.date;
            if (scroll) {
                var target = document.getElementById('appointment');
                if (target) target.scrollIntoView({ behavior: 'smooth', block: 'start' });
            }
            var first = form.querySelector('[name="name"]');
            if (first) setTimeout(function () { first.focus({ preventScroll: true }); }, 500);
        }

        if (dept) dept.addEventListener('change', filterDoctors);
        if (doctor) doctor.addEventListener('change', deptFromDoctor);

        // 1. arriving from another page with the details in the URL
        var q = new URLSearchParams(location.search);
        if (q.get('dept') || q.get('doctor') || q.get('date')) {
            prefill({ dept: q.get('dept'), doctor: q.get('doctor'), date: q.get('date') }, true);
        } else {
            filterDoctors();
        }

        // 2. links on this page that carry a department or doctor
        document.addEventListener('click', function (e) {
            var a = e.target.closest ? e.target.closest('a') : null;
            if (!a) return;
            if (a.hasAttribute('data-dept') || a.hasAttribute('data-doctor')) {
                prefill({ dept: a.getAttribute('data-dept'), doctor: a.getAttribute('data-doctor') }, false);
                return;
            }
            var href = a.getAttribute('href') || '';
            if (href.indexOf('doctor=') === -1 && href.indexOf('dept=') === -1) return;
            var url = new URL(a.href, location.href);
            if (url.pathname !== location.pathname) return;
            e.preventDefault();
            prefill({ dept: url.searchParams.get('dept'), doctor: url.searchParams.get('doctor') }, true);
        });

        // 3. a doctor's "preferred date" picker on this same page
        document.addEventListener('submit', function (e) {
            var f = e.target;
            if (!f.classList || !f.classList.contains('doc-date')) return;
            e.preventDefault();
            var fd = new FormData(f);
            prefill({ dept: fd.get('dept'), doctor: fd.get('doctor'), date: fd.get('date') }, true);
        });

        // report upload: size and type, checked before anything is sent
        if (file) {
            file.addEventListener('change', function () {
                var f = file.files && file.files[0];
                var msg = '';
                if (f && f.size > MAX_BYTES) msg = 'This file is larger than 8 MB. Please choose a smaller file, or send it on WhatsApp.';
                else if (f && !/\.(pdf|jpe?g|png)$/i.test(f.name)) msg = 'Please upload a PDF, JPG or PNG file.';
                file.setCustomValidity(msg);
                if (msg) file.reportValidity();
            });
        }

        function reference() {
            var d = new Date();
            var stamp = String(d.getFullYear()).slice(2) +
                ('0' + (d.getMonth() + 1)).slice(-2) + ('0' + d.getDate()).slice(-2);
            return 'ADV-' + stamp + '-' + Math.floor(1000 + Math.random() * 9000);
        }

        function mailFallback(fd, ref) {
            var skip = { 'form-name': 1, 'bot-field': 1, report: 1, consent: 1 };
            var lines = ['Reference: ' + ref];
            fd.forEach(function (v, k) {
                if (skip[k] || typeof v !== 'string') return;
                lines.push(k.charAt(0).toUpperCase() + k.slice(1) + ': ' + v);
            });
            var up = file && file.files && file.files[0];
            if (up) lines.push('Report selected: ' + up.name + ' (please attach it to this email)');
            lines.push('Consent to be contacted: yes');
            var url = 'mailto:info@advityahealthcares.com' +
                '?subject=' + encodeURIComponent('Baruipur appointment request ' + ref + ' - ' + (fd.get('name') || '')) +
                '&body=' + encodeURIComponent(lines.join('\n'));
            if (window.ADV_MAILTO) window.ADV_MAILTO(url);
            else window.location.href = url;
        }

        function confirmation(fd, ref, viaEmail) {
            var box = el('div', 'form-ok');
            box.setAttribute('role', 'status');
            var icon = el('i', 'fa-regular fa-circle-check');
            icon.setAttribute('aria-hidden', 'true');
            box.appendChild(icon);
            box.appendChild(el('h3', null, 'Thank you, ' + (fd.get('name') || 'we have your request') + '.'));
            box.appendChild(el('p', null, viaEmail
                ? 'Your email app has opened with your appointment request filled in. Please press Send so that it reaches the hospital.'
                : 'We have received your appointment request for Advitya Hospital Baruipur.'));
            if (viaEmail && file && file.files && file.files[0]) {
                box.appendChild(el('p', null, 'Please attach your report (' + file.files[0].name + ') to that email.'));
            }
            box.appendChild(el('span', 'ref', 'Reference: ' + ref));
            box.appendChild(el('p', null, 'The hospital team will call you on ' + (fd.get('mobile') || 'your mobile number') +
                ' to confirm your appointment. Please keep this reference number.'));
            box.appendChild(el('p', null, 'For an emergency, call ' + EMERGENCY + ' or ' + HOSPITAL + ' now.'));
            form.innerHTML = '';
            form.appendChild(box);
            box.scrollIntoView({ behavior: 'smooth', block: 'center' });
        }

        /* The lead itself goes to the CRM (js/crm-lead.js, keyed in
           js/crm-config.js). The Netlify post stays because it is what
           carries the uploaded report; if both fail the request is handed
           to the visitor's mail app as before. */
        function toCRM(fd, ref) {
            if (!window.AdvCRM || !AdvCRM.enabled()) return Promise.resolve(false);
            var up = file && file.files && file.files[0];
            return AdvCRM.post({
                name: fd.get('name'),
                phone: fd.get('mobile'),
                email: fd.get('email'),
                city: 'Baruipur',
                product: fd.get('department'),
                title: 'Appointment request',
                lines: {
                    'Reference': ref,
                    'Centre': fd.get('centre') || 'Advitya Hospital Baruipur',
                    'Age': fd.get('age'),
                    'Gender': fd.get('gender'),
                    'Department': fd.get('department'),
                    'Preferred doctor': fd.get('doctor') || 'No preference',
                    'Preferred date': fd.get('date'),
                    'Symptoms': fd.get('symptoms'),
                    'Report attached': up ? up.name : 'None',
                    'Consent to contact': fd.get('consent') ? 'Yes' : 'No'
                }
            });
        }

        form.addEventListener('submit', function (e) {
            e.preventDefault();
            if (err) err.hidden = true;
            if (!form.reportValidity()) return;

            var ref = reference();
            var refInput = form.querySelector('[name="reference"]');
            if (refInput) refInput.value = ref;

            var btn = form.querySelector('[type="submit"]');
            if (btn) { btn.disabled = true; btn.textContent = 'Sending your request...'; }

            var fd = new FormData(form);
            var crm = toCRM(fd, ref);

            fetch(form.getAttribute('action') || location.pathname, { method: 'POST', body: fd })
                .then(function (r) {
                    if (!r.ok) throw new Error('HTTP ' + r.status);
                    return true;
                })
                .catch(function () { return false; })
                .then(function (filed) {
                    return crm.then(function (sent) {
                        if (filed || sent) { confirmation(fd, ref, false); return; }
                        mailFallback(fd, ref);
                        confirmation(fd, ref, true);
                    });
                });
        });
    });
})();
