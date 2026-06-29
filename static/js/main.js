/* ============================
   ЭЛЕКТРОН — main.js
   ============================ */

document.addEventListener('DOMContentLoaded', () => {

    // ───── CATALOG DROPDOWN ─────
    const catalogToggle = document.getElementById('catalogToggle');
    const catalogDropdown = document.getElementById('catalogDropdown');
    if (catalogToggle && catalogDropdown) {
        catalogToggle.addEventListener('click', (e) => {
            e.stopPropagation();
            catalogDropdown.classList.toggle('open');
        });
        document.addEventListener('click', () => catalogDropdown.classList.remove('open'));
        catalogDropdown.addEventListener('click', e => e.stopPropagation());
    }

    // ───── SEARCH AUTOCOMPLETE ─────
    const searchInput = document.getElementById('searchInput');
    const searchDropdown = document.getElementById('searchDropdown');
    let searchTimer;

    if (searchInput && searchDropdown) {
        searchInput.addEventListener('input', () => {
            clearTimeout(searchTimer);
            const q = searchInput.value.trim();
            if (q.length < 2) {
                searchDropdown.classList.remove('active');
                searchDropdown.innerHTML = '';
                return;
            }
            searchTimer = setTimeout(() => fetchSearch(q), 250);
        });

        searchInput.addEventListener('keydown', (e) => {
            if (e.key === 'Enter') {
                const q = searchInput.value.trim();
                if (q) window.location.href = `/catalog/?q=${encodeURIComponent(q)}`;
            }
            if (e.key === 'Escape') {
                searchDropdown.classList.remove('active');
            }
        });

        document.addEventListener('click', (e) => {
            if (!e.target.closest('#searchWrapper')) {
                searchDropdown.classList.remove('active');
            }
        });
    }

    async function fetchSearch(q) {
        try {
            const res = await fetch(`/api/search/?q=${encodeURIComponent(q)}`);
            if (!res.ok) return;
            const data = await res.json();
            renderSearchDropdown(data, q);
        } catch (err) {
            console.error('Search error:', err);
        }
    }

    function renderSearchDropdown(items, q) {
        if (!searchDropdown) return;
        if (!items || items.length === 0) {
            searchDropdown.innerHTML = `<div class="search-no-results">По запросу «${q}» ничего не найдено</div>`;
            searchDropdown.classList.add('active');
            return;
        }
        searchDropdown.innerHTML = items.map(item => {
            const name = highlight(item.name, q);
            const imgHtml = item.image_url
                ? `<img src="${item.image_url}" alt="${item.name}" class="search-item__img" />`
                : `<div class="search-item__img-placeholder">📦</div>`;
            return `
            <a href="${item.url}" class="search-item">
                ${imgHtml}
                <div class="search-item__info">
                    <div class="search-item__name">${name}</div>
                    <div class="search-item__meta">${item.category_name}</div>
                </div>
                <span class="search-item__price">${formatPrice(item.price)} ₽</span>
            </a>`;
        }).join('');
        searchDropdown.classList.add('active');
    }

    function highlight(text, q) {
        const escaped = q.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
        return text.replace(new RegExp(`(${escaped})`, 'gi'), '<strong>$1</strong>');
    }

    function formatPrice(price) {
        return Math.round(price).toLocaleString('ru-RU');
    }

    // ───── HERO SLIDER ─────
    const heroTrack = document.getElementById('heroTrack');
    if (heroTrack) {
        const slides = heroTrack.querySelectorAll('.slide');
        const dots = document.querySelectorAll('#heroDots .dot');
        const prevBtn = document.getElementById('heroPrev');
        const nextBtn = document.getElementById('heroNext');
        let current = 0;
        let autoplayTimer;

        function goTo(idx) {
            current = (idx + slides.length) % slides.length;
            heroTrack.style.transform = `translateX(-${current * 100}%)`;
            dots.forEach((d, i) => d.classList.toggle('dot--active', i === current));
        }

        if (prevBtn) prevBtn.addEventListener('click', () => { goTo(current - 1); resetAutoplay(); });
        if (nextBtn) nextBtn.addEventListener('click', () => { goTo(current + 1); resetAutoplay(); });
        dots.forEach((dot, i) => dot.addEventListener('click', () => { goTo(i); resetAutoplay(); }));

        function startAutoplay() {
            autoplayTimer = setInterval(() => goTo(current + 1), 5000);
        }
        function resetAutoplay() {
            clearInterval(autoplayTimer);
            startAutoplay();
        }

        if (slides.length > 1) startAutoplay();
    }

    // ───── PRODUCT CARD SLIDER (hover) ─────
    document.querySelectorAll('.product-card').forEach(card => {
        const slider = card.querySelector('.card-slider');
        if (!slider) return;
        const imgs = slider.querySelectorAll('.card-slider__img');
        const dotsContainer = card.querySelector('.card-slider__dots');
        const cardDots = dotsContainer ? dotsContainer.querySelectorAll('.card-dot') : [];
        if (imgs.length <= 1) return;

        let currentImg = 0;
        let sliderTimer;

        function showImg(idx) {
            imgs[currentImg].classList.remove('card-slider__img--active');
            cardDots[currentImg]?.classList.remove('card-dot--active');
            currentImg = (idx + imgs.length) % imgs.length;
            imgs[currentImg].classList.add('card-slider__img--active');
            cardDots[currentImg]?.classList.add('card-dot--active');
        }

        card.addEventListener('mouseenter', () => {
            sliderTimer = setInterval(() => showImg(currentImg + 1), 1200);
        });
        card.addEventListener('mouseleave', () => {
            clearInterval(sliderTimer);
            showImg(0);
        });

        cardDots.forEach((dot, i) => {
            dot.addEventListener('click', (e) => {
                e.stopPropagation();
                showImg(i);
            });
        });

        // Navigate to product on gallery click
        const galleryDiv = card.querySelector('.product-card__gallery');
        if (galleryDiv) {
            galleryDiv.addEventListener('click', (e) => {
                if (e.target.closest('.card-quickview')) return;
                if (e.target.closest('.card-dot')) return;
                window.location.href = galleryDiv.dataset.href;
            });
        }
    });

    // ───── PRODUCT DETAIL GALLERY ─────
    const mainImg = document.getElementById('mainGalleryImg');
    const thumbsContainer = document.getElementById('galleryThumbs');
    if (mainImg && thumbsContainer) {
        const thumbs = thumbsContainer.querySelectorAll('.thumb');
        thumbs.forEach(thumb => {
            thumb.addEventListener('click', () => {
                mainImg.src = thumb.dataset.src;
                thumbs.forEach(t => t.classList.remove('thumb--active'));
                thumb.classList.add('thumb--active');
            });
        });

        // Open fullscreen modal on click
        mainImg.addEventListener('click', () => {
            openModal(parseInt(mainImg.closest('.product-detail__gallery').querySelector('.thumb--active')?.dataset.idx || '0'));
        });
    }

    // ───── FULLSCREEN IMAGE MODAL ─────
    const imgModal = document.getElementById('imgModal');
    const imgModalImg = document.getElementById('imgModalImg');
    const imgModalClose = document.getElementById('imgModalClose');
    const imgModalPrev = document.getElementById('imgModalPrev');
    const imgModalNext = document.getElementById('imgModalNext');
    const imgModalOverlay = document.getElementById('imgModalOverlay');

    let modalImages = window.productImages || [];
    let modalCurrent = 0;

    function openModal(idx = 0) {
        if (!imgModal || !modalImages.length) return;
        modalCurrent = idx;
        imgModal.classList.add('open');
        document.body.style.overflow = 'hidden';
        imgModalImg.src = modalImages[modalCurrent];
    }

    function closeModal() {
        if (!imgModal) return;
        imgModal.classList.remove('open');
        document.body.style.overflow = '';
    }

    function modalNav(dir) {
        modalCurrent = (modalCurrent + dir + modalImages.length) % modalImages.length;
        imgModalImg.src = modalImages[modalCurrent];
    }

    if (imgModalClose) imgModalClose.addEventListener('click', closeModal);
    if (imgModalOverlay) imgModalOverlay.addEventListener('click', closeModal);
    if (imgModalPrev) imgModalPrev.addEventListener('click', () => modalNav(-1));
    if (imgModalNext) imgModalNext.addEventListener('click', () => modalNav(1));

    document.addEventListener('keydown', (e) => {
        if (!imgModal?.classList.contains('open')) return;
        if (e.key === 'Escape') closeModal();
        if (e.key === 'ArrowLeft') modalNav(-1);
        if (e.key === 'ArrowRight') modalNav(1);
    });

    // ───── PRODUCT DETAIL TABS ─────
    const tabBtns = document.querySelectorAll('.tab-btn');
    const tabContents = document.querySelectorAll('.tab-content');

    tabBtns.forEach(btn => {
        btn.addEventListener('click', () => {
            const tabId = btn.dataset.tab;
            tabBtns.forEach(b => b.classList.remove('tab-btn--active'));
            tabContents.forEach(c => c.classList.remove('tab-content--active'));
            btn.classList.add('tab-btn--active');
            const target = document.getElementById(`tab-${tabId}`);
            if (target) target.classList.add('tab-content--active');
        });
    });

    // Open reviews tab if hash = #reviews
    if (window.location.hash === '#reviews') {
        const reviewBtn = document.querySelector('[data-tab="reviews"]');
        if (reviewBtn) reviewBtn.click();
        setTimeout(() => {
            const rev = document.getElementById('reviews');
            if (rev) rev.scrollIntoView({ behavior: 'smooth' });
        }, 100);
    }
    if (window.location.hash === '#characteristics') {
        const charBtn = document.querySelector('[data-tab="characteristics"]');
        if (charBtn) charBtn.click();
    }

    // ───── STAR RATING INPUT ─────
    const starRatingInput = document.getElementById('starRatingInput');
    const ratingInput = document.getElementById('ratingInput');

    if (starRatingInput && ratingInput) {
        const stars = starRatingInput.querySelectorAll('.star-input');

        function setStars(val) {
            stars.forEach((s, i) => {
                s.classList.toggle('active', i < val);
            });
            ratingInput.value = val;
        }

        stars.forEach((star, i) => {
            star.addEventListener('click', () => setStars(i + 1));
            star.addEventListener('mouseenter', () => {
                stars.forEach((s, j) => s.classList.toggle('active', j <= i));
            });
        });
        starRatingInput.addEventListener('mouseleave', () => {
            const val = parseInt(ratingInput.value) || 0;
            setStars(val);
        });
    }

    // ───── GRID / LIST VIEW TOGGLE ─────
    const gridView = document.getElementById('gridView');
    const listView = document.getElementById('listView');
    const productsGrid = document.getElementById('productsGrid');

    if (gridView && listView && productsGrid) {
        gridView.addEventListener('click', () => {
            productsGrid.style.gridTemplateColumns = '';
            productsGrid.classList.remove('products-list');
            gridView.classList.add('view-btn--active');
            listView.classList.remove('view-btn--active');
        });
        listView.addEventListener('click', () => {
            productsGrid.style.gridTemplateColumns = '1fr';
            productsGrid.classList.add('products-list');
            listView.classList.add('view-btn--active');
            gridView.classList.remove('view-btn--active');
        });
    }

    // ───── AUTO-DISMISS MESSAGES ─────
    document.querySelectorAll('.alert').forEach(alert => {
        setTimeout(() => {
            alert.style.transition = 'opacity 0.5s';
            alert.style.opacity = '0';
            setTimeout(() => alert.remove(), 500);
        }, 4000);
    });

    // ───── CATEGORY FILTER FORM AUTO-SUBMIT ─────
    const filterForm = document.getElementById('filterForm');
    if (filterForm) {
        filterForm.querySelectorAll('input[type="radio"], input[type="checkbox"]').forEach(inp => {
            inp.addEventListener('change', () => filterForm.submit());
        });
    }

});

// ───── CART: add to cart buttons ─────
document.addEventListener('click', async (e) => {
    const btn = e.target.closest('.btn-buy, [data-product]');
    if (!btn) return;
    const productId = btn.dataset.product;
    if (!productId) return;
    e.preventDefault();
    try {
        const res = await fetch(`/cart/add/${productId}/`, {
            method: 'POST',
            headers: {'Content-Type': 'application/json', 'X-CSRFToken': getCsrf()},
            body: JSON.stringify({qty: 1})
        });
        const data = await res.json();
        if (data.ok) {
            updateCartBadge(data.count);
            showToast('Товар добавлен в корзину 🛒');
        }
    } catch(e) { console.error(e); }
});

// ───── CART PAGE: qty / remove ─────
document.querySelectorAll('.qty-control').forEach(ctrl => {
    const id = ctrl.dataset.id;
    const input = ctrl.querySelector('.qty-input');
    const minus = ctrl.querySelector('.qty-btn--minus');
    const plus = ctrl.querySelector('.qty-btn--plus');

    async function updateQty(qty) {
        const res = await fetch(`/cart/update/${id}/`, {
            method: 'POST',
            headers: {'Content-Type': 'application/json', 'X-CSRFToken': getCsrf()},
            body: JSON.stringify({qty})
        });
        const data = await res.json();
        if (data.ok) {
            updateCartBadge(data.count);
            document.querySelectorAll('#cartTotal, #headerCartTotal').forEach(el => {
                el.textContent = parseInt(data.total).toLocaleString('ru-RU') + ' ₽';
            });
        }
    }

    if (minus) minus.addEventListener('click', () => {
        const v = Math.max(1, parseInt(input.value) - 1);
        input.value = v; updateQty(v);
    });
    if (plus) plus.addEventListener('click', () => {
        const v = parseInt(input.value) + 1;
        input.value = v; updateQty(v);
    });
    if (input) input.addEventListener('change', () => {
        const v = Math.max(1, parseInt(input.value) || 1);
        input.value = v; updateQty(v);
    });
});

document.querySelectorAll('.cart-item__remove').forEach(btn => {
    btn.addEventListener('click', async () => {
        const id = btn.dataset.id;
        const res = await fetch(`/cart/remove/${id}/`, {
            method: 'POST',
            headers: {'X-CSRFToken': getCsrf()}
        });
        const data = await res.json();
        if (data.ok) {
            document.getElementById(`cart-item-${id}`)?.remove();
            updateCartBadge(data.count);
            if (data.count === 0) location.reload();
        }
    });
});

// ───── FAVORITES: toggle ─────
document.querySelectorAll('.fav-toggle, [data-fav]').forEach(btn => {
    btn.addEventListener('click', async (e) => {
        e.preventDefault();
        const id = btn.dataset.fav || btn.dataset.id;
        if (!id) return;
        const res = await fetch(`/favorites/toggle/${id}/`, {
            method: 'POST',
            headers: {'X-CSRFToken': getCsrf()}
        });
        const data = await res.json();
        if (data.ok) {
            btn.classList.toggle('fav-toggle--active', data.added);
            updateFavBadge(data.count);
        }
    });
});

// ───── FAVORITES PAGE: add to cart / remove ─────
document.querySelectorAll('.fav-add-cart').forEach(btn => {
    btn.addEventListener('click', async () => {
        const id = btn.dataset.id;
        const res = await fetch(`/cart/add/${id}/`, {
            method: 'POST',
            headers: {'Content-Type': 'application/json', 'X-CSRFToken': getCsrf()},
            body: JSON.stringify({qty: 1})
        });
        const data = await res.json();
        if (data.ok) { updateCartBadge(data.count); showToast('Товар добавлен в корзину 🛒'); }
    });
});

document.querySelectorAll('.fav-remove').forEach(btn => {
    btn.addEventListener('click', async () => {
        const id = btn.dataset.id;
        const res = await fetch(`/favorites/toggle/${id}/`, {
            method: 'POST',
            headers: {'X-CSRFToken': getCsrf()}
        });
        const data = await res.json();
        if (data.ok) { document.getElementById(`fav-item-${id}`)?.remove(); updateFavBadge(data.count); }
    });
});

// ───── HELPERS ─────
function getCsrf() {
    return document.cookie.split(';').map(c => c.trim()).find(c => c.startsWith('csrftoken='))?.split('=')[1] || '';
}

function updateCartBadge(count) {
    document.querySelectorAll('.header__action--badge .action-badge').forEach(b => {
        if (b.closest('a')?.href?.includes('/cart/')) { b.textContent = count; b.style.display = count ? '' : 'none'; }
    });
}

function updateFavBadge(count) {
    document.querySelectorAll('.header__action--badge .action-badge').forEach(b => {
        if (b.closest('a')?.href?.includes('/favorites/')) { b.textContent = count; b.style.display = count ? '' : 'none'; }
    });
}

function showToast(msg) {
    const t = document.createElement('div');
    t.className = 'toast-msg';
    t.textContent = msg;
    t.style.cssText = 'position:fixed;bottom:24px;right:24px;background:#222;color:#fff;padding:12px 20px;border-radius:8px;z-index:9999;font-size:14px;box-shadow:0 4px 16px rgba(0,0,0,0.2);';
    document.body.appendChild(t);
    setTimeout(() => { t.style.opacity='0'; t.style.transition='opacity 0.4s'; setTimeout(() => t.remove(), 400); }, 2500);
}

// ───── BRAND SLIDER ─────
(function() {
    const track = document.getElementById('brandTrack');
    const viewport = document.getElementById('brandViewport');
    const prevBtn = document.getElementById('brandPrev');
    const nextBtn = document.getElementById('brandNext');
    if (!track) return;

    const slides = track.querySelectorAll('.brand-slide');
    if (slides.length === 0) return;

    const slideWidth = slides[0].offsetWidth;
    const visibleCount = Math.floor(viewport.offsetWidth / slideWidth) || 1;
    let current = 0;
    let maxIndex = slides.length - visibleCount;
    if (maxIndex < 0) maxIndex = 0;

    function goTo(idx) {
        current = Math.max(0, Math.min(idx, maxIndex));
        track.style.transform = `translateX(-${current * slideWidth}px)`;
    }

    if (prevBtn) prevBtn.addEventListener('click', () => { goTo(current - 1); resetAuto(); });
    if (nextBtn) nextBtn.addEventListener('click', () => { goTo(current + 1); resetAuto(); });

    let autoTimer = setInterval(() => {
        if (current >= maxIndex) goTo(0);
        else goTo(current + 1);
    }, 4000);

    function resetAuto() {
        clearInterval(autoTimer);
        autoTimer = setInterval(() => {
            if (current >= maxIndex) goTo(0);
            else goTo(current + 1);
        }, 4000);
    }
})();
