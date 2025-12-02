export function scrollToTop() {
    window.scrollTo({ top: 0, behavior: 'smooth' });
}

export function copyToClipboard(text) {
    navigator.clipboard.writeText(text).then(() => {
        // Show feedback
        const feedback = document.createElement('div');
        feedback.textContent = 'Copied!';
        feedback.className = 'copy-feedback';
        document.body.appendChild(feedback);
        setTimeout(() => feedback.remove(), 2000);
    });
}

export function getElementOffset(el) {
    const rect = el.getBoundingClientRect();
    return {
        top: rect.top + window.scrollY,
        left: rect.left + window.scrollX
    };
}
