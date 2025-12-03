import React, { useState, useEffect } from 'react';

const Settings = ({ onSave }) => {
    const [settings, setSettings] = useState({
        notifications: true,
        theme: 'light',
        autoSave: true,
        taskLimit: 100,
        defaultPriority: 3
    });

    useEffect(() => {
        // Load from localStorage
        const saved = localStorage.getItem('taskManagerSettings');
        if (saved) {
            setSettings(JSON.parse(saved));
        }
    }, []);

    const handleChange = (e) => {
        const { name, value, type, checked } = e.target;
        setSettings(prev => ({
            ...prev,
            [name]: type === 'checkbox' ? checked : value
        }));
    };

    const handleSave = () => {
        localStorage.setItem('taskManagerSettings', JSON.stringify(settings));
        onSave(settings);
    };

    return (
        <div className="settings-panel">
            <h3>Application Settings</h3>
            
            <div className="setting-group">
                <label>
                    <input
                        type="checkbox"
                        name="notifications"
                        checked={settings.notifications}
                        onChange={handleChange}
                    />
                    Email Notifications
                </label>
            </div>
            
            <div className="setting-group">
                <label>Theme:</label>
                <select name="theme" value={settings.theme} onChange={handleChange}>
                    <option value="light">Light</option>
                    <option value="dark">Dark</option>
                    <option value="auto">System</option>
                </select>
            </div>
            
            <div className="setting-group">
                <label>Default Priority:</label>
                <select name="defaultPriority" value={settings.defaultPriority} onChange={handleChange}>
                    {[1,2,3,4,5].map(p => (
                        <option key={p} value={p}>{p}</option>
                    ))}
                </select>
            </div>
            
            <div className="settings-actions">
                <button onClick={handleSave}>Save Settings</button>
                <button onClick={() => localStorage.removeItem('taskManagerSettings')}>Reset</button>
            </div>
        </div>
    );
};

export default Settings;
