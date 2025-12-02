const LOG_LEVELS = {
    DEBUG: 0,
    INFO: 1,
    WARN: 2,
    ERROR: 3
};

const currentLevel = LOG_LEVELS.INFO;

export function log(level, message, data = null) {
    if (LOG_LEVELS[level] < currentLevel) return;
    
    const timestamp = new Date().toISOString();
    const logEntry = `[${timestamp}] ${level}: ${message}`;
    
    if (data) {
        console[level.toLowerCase()](logEntry, data);
    } else {
        console[level.toLowerCase()](logEntry);
    }
}

export const debug = (message, data) => log('DEBUG', message, data);
export const info = (message, data) => log('INFO', message, data);
export const warn = (message, data) => log('WARN', message, data);
export const error = (message, data) => log('ERROR', message, data);
