export function validateEmail(email) {
    const re = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    return re.test(email);
}

export function validateTaskName(name) {
    return name && name.trim().length >= 3 && name.trim().length <= 100;
}

export function validatePassword(password) {
    return password && password.length >= 6;
}

export function validateForm(formData) {
    const errors = {};
    if (!formData.name || !validateTaskName(formData.name)) {
        errors.name = 'Task name must be 3-100 characters';
    }
    if (formData.email && !validateEmail(formData.email)) {
        errors.email = 'Invalid email format';
    }
    return errors;
}
