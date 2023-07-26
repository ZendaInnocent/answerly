// reset answer form after submission
document.addEventListener('htmx:afterSwap', function (event) {
    const form = document.querySelector('form');
    form.reset()
})