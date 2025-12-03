import React from 'react';
import { Link } from 'react-router-dom';

const Navbar = ({ user, onLogout }) => {
    return (
        <nav className="navbar">
            <div className="nav-brand">
                <Link to="/">TaskManager</Link>
            </div>
            <div className="nav-links">
                <Link to="/tasks">Tasks</Link>
                <Link to="/dashboard">Dashboard</Link>
                <Link to="/reports">Reports</Link>
                {user ? (
                    <>
                        <Link to="/profile">Profile</Link>
                        <button onClick={onLogout} className="logout-btn">Logout</button>
                    </>
                ) : (
                    <>
                        <Link to="/login">Login</Link>
                        <Link to="/register">Register</Link>
                    </>
                )}
            </div>
        </nav>
    );
};

export default Navbar;
