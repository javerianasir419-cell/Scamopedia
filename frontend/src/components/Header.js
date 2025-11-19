// /frontend/src/components/Header.js

import React, { useContext } from 'react';
import { Link } from 'react-router-dom';
import AuthContext from '../context/AuthContext';

const Header = () => {
    let { user, logoutUser } = useContext(AuthContext);

    return (
        <nav className="main-header-nav">
            <div className="header-logo-area">
                {/* Optional: You can add your main logo/title here later */}
                {/* <Link to="/" className="header-link">SCAMOPEDIA</Link> */}
            </div>
            
            <div className="header-auth-controls">
                {user ? (
                    // --- Logged In View ---
                    <>
                        <button onClick={logoutUser} className="header-logout-button">Logout</button>
                    </>
                ) : (
                    // --- Logged Out View ---
                    <>
                        <Link to="/login" className="header-link">Login</Link>
                        <Link to="/register" className="header-link">Register</Link>
                    </>
                )}
            </div>
        </nav>
    );
};

export default Header;