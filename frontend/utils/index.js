export { formatDate, formatTimeAgo, isOverdue, getDaysUntil } from './date_fmt';
export { truncate, capitalize, slugify, debounce } from './string_utils';
export { validateEmail, validateTaskName, validatePassword, validateForm } from './validator';
export { scrollToTop, copyToClipboard, getElementOffset } from './dom_utils';
export { setItem, getItem, removeItem, clearAll } from './storage';
export { debug, info, warn, error } from './logger';
export { fadeIn, fadeOut, slideDown } from './animation';

// Priority helpers
export function getPriorityColor(priority) {
    const colors = ['#28a745', '#ffc107', '#fd7e14', '#dc3545', '#6f42c1'];
    return colors[priority - 1] || colors[2];
}

export function getPriorityLabel(priority) {
    const labels = ['Low', 'Medium', 'High', 'Urgent', 'Critical'];
    return labels[priority - 1] || 'Medium';
}
