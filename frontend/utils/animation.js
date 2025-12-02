export function fadeIn(element, duration = 300) {
    element.style.opacity = '0';
    element.style.transition = `opacity ${duration}ms ease-in`;
    element.style.display = 'block';
    setTimeout(() => {
        element.style.opacity = '1';
    }, 10);
}

export function fadeOut(element, duration = 300, callback) {
    element.style.opacity = '1';
    element.style.transition = `opacity ${duration}ms ease-out`;
    element.style.opacity = '0';
    setTimeout(() => {
        element.style.display = 'none';
        if (callback) callback();
    }, duration);
}

export function slideDown(element, duration = 300) {
    element.style.height = '0';
    element.style.overflow = 'hidden';
    element.style.transition = `height ${duration}ms ease-out`;
    element.style.display = 'block';
    const height = element.scrollHeight;
    element.style.height = height + 'px';
    setTimeout(() => element.style.height = 'auto', duration);
}
