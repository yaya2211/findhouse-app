// ===== Halaman login: tampilkan form Daftar / Masuk =====
document.querySelectorAll('[data-show]').forEach(btn => {
    btn.addEventListener('click', () => {
        ['welcome', 'register', 'login'].forEach(id => {
            document.getElementById(id).hidden = id !== btn.dataset.show;
        });
    });
});

// ===== Tombol Bagikan (halaman detail) =====
const share = document.getElementById('share');
if (share) {
    share.addEventListener('click', async () => {
        try {
            if (navigator.share) {
                await navigator.share({ title: document.querySelector('h1').textContent, url: location.href });
            } else {
                await navigator.clipboard.writeText(location.href);
                share.textContent = 'Link disalin';
            }
        } catch (e) { }
    });
}

// ===== Halaman utama =====
const search = document.getElementById('search');

if (search) {
    let favorites = [];
    try { favorites = JSON.parse(localStorage.getItem('fh_fav')) || []; } catch (e) { }
    let category = '';
    let onlyFav = false;

    const cats = document.querySelectorAll('.cat');
    const navFav = document.getElementById('navFav');
    const title = document.getElementById('judul');
    const empty = document.getElementById('empty');
    const goToList = () => title.scrollIntoView({ behavior: 'smooth', block: 'start' });

    function filterCards() {
        const q = search.value.toLowerCase();
        let shown = 0;
        document.querySelectorAll('.card').forEach(card => {
            const match = card.dataset.search.toLowerCase().includes(q)
                && (!category || card.dataset.category.toLowerCase() === category)
                && (!onlyFav || favorites.includes(card.querySelector('.fav').dataset.id));
            card.hidden = !match;
            if (match) shown++;
        });
        cats.forEach(b => b.classList.toggle('active', b.dataset.category === category));
        navFav.classList.toggle('active', onlyFav);

        let name = onlyFav ? 'Favorit' : 'Rumah Populer';
        if (category) name = category[0].toUpperCase() + category.slice(1);
        title.textContent = `${name} (${shown})`;
        empty.hidden = shown > 0;
        empty.textContent = onlyFav ? 'Belum ada favorit. Tekan ikon hati di kartu.' : 'Belum ada data yang cocok.';
    }

    document.querySelectorAll('.fav').forEach(btn => {
        btn.classList.toggle('on', favorites.includes(btn.dataset.id));
        btn.addEventListener('click', e => {
            e.preventDefault();
            const id = btn.dataset.id;
            favorites = favorites.includes(id) ? favorites.filter(f => f !== id) : [...favorites, id];
            btn.classList.toggle('on', favorites.includes(id));
            try { localStorage.setItem('fh_fav', JSON.stringify(favorites)); } catch (err) { }
            filterCards();
        });
    });

    search.addEventListener('input', filterCards);

    cats.forEach(btn => {
        btn.addEventListener('click', () => {
            category = category === btn.dataset.category ? '' : btn.dataset.category;
            filterCards();
            goToList();
        });
    });

    document.getElementById('viewAll').addEventListener('click', () => {
        category = ''; onlyFav = false; search.value = '';
        filterCards();
        goToList();
    });

    document.getElementById('navSearch').addEventListener('click', () => {
        window.scrollTo({ top: 0, behavior: 'smooth' });
        search.focus({ preventScroll: true });
    });

    navFav.addEventListener('click', () => {
        onlyFav = !onlyFav;
        filterCards();
        goToList();
    });

    document.getElementById('bell').addEventListener('click', () => {
        const panel = document.getElementById('notif');
        panel.hidden = !panel.hidden;
    });

    filterCards();
}