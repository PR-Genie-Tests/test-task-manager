import React, { useState } from 'react';

const UserProfile = ({ user, onUpdateProfile }) => {
    const [editing, setEditing] = useState(false);
    const [profileData, setProfileData] = useState({
        firstName: user?.firstName || '',
        lastName: user?.lastName || '',
        email: user?.email || '',
        theme: user?.preferences?.theme || 'light'
    });

    const handleSave = () => {
        onUpdateProfile(profileData);
        setEditing(false);
    };

    return (
        <div className="user-profile">
            <div className="profile-header">
                <img src={user?.avatar || '/default-avatar.png'} alt="Profile" className="avatar" />
                <h2>{user?.username}</h2>
            </div>
            
            {editing ? (
                <div className="edit-profile">
                    <div className="form-group">
                        <label>First Name</label>
                        <input
                            value={profileData.firstName}
                            onChange={(e) => setProfileData({...profileData, firstName: e.target.value})}
                        />
                    </div>
                    <div className="form-group">
                        <label>Last Name</label>
                        <input
                            value={profileData.lastName}
                            onChange={(e) => setProfileData({...profileData, lastName: e.target.value})}
                        />
                    </div>
                    <div className="form-group">
                        <label>Theme</label>
                        <select value={profileData.theme} onChange={(e) => setProfileData({...profileData, theme: e.target.value})}>
                            <option value="light">Light</option>
                            <option value="dark">Dark</option>
                            <option value="auto">Auto</option>
                        </select>
                    </div>
                    <div className="profile-actions">
                        <button onClick={handleSave}>Save</button>
                        <button onClick={() => setEditing(false)}>Cancel</button>
                    </div>
                </div>
            ) : (
                <div className="profile-info">
                    <p><strong>Email:</strong> {user?.email}</p>
                    <p><strong>Member since:</strong> {user?.created_at}</p>
                    <p><strong>Tasks completed:</strong> {user?.stats?.completed || 0}</p>
                    <button onClick={() => setEditing(true)}>Edit Profile</button>
                </div>
            )}
        </div>
    );
};

export default UserProfile;
