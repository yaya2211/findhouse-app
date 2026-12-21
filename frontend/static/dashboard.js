// Konfirmasi sebelum menghapus
document.querySelectorAll('.delete-form').forEach(form => {
    form.addEventListener('submit', e => {
        if (!confirm('Hapus data ini?')) e.preventDefault();
    });
});

// Pratinjau foto dari link
const imageInput = document.getElementById('image');
const preview = document.getElementById('preview');

function showPreview() {
    preview.hidden = !imageInput.value;
    if (imageInput.value) preview.src = imageInput.value;
}
preview.addEventListener('error', () => { preview.hidden = true; });
imageInput.addEventListener('input', showPreview);
showPreview();

// Pencarian di daftar rumah
document.getElementById('filter').addEventListener('input', e => {
    const q = e.target.value.toLowerCase();
    const items = [...document.querySelectorAll('.item')];
    items.forEach(item => {
        item.hidden = !item.dataset.search.toLowerCase().includes(q);
    });
    document.getElementById('notFound').hidden = !items.length || items.some(i => !i.hidden);
});