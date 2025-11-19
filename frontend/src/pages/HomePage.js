// /frontend/src/pages/HomePage.js

import React from 'react';
import { Link } from 'react-router-dom'; // Import Link

const HomePage = () => {
    return (
        <div className="home-page-container">
            <div className="home-title-block"> 
                
                <h1 className="logo-title">SCAMOPEDIA</h1> 
                
                <p className="logo-subtitle">
                    Stay informed. Stay safe. Share scams in your area.
                </p>
                
                <div style={{ marginTop: '30px' }}>
                    <Link to="/users">
                        <button className="home-nav-button">Users</button>
                    </Link>
                    <Link to="/scams">
                        <button className="home-nav-button">Scams</button>
                    </Link>
                    <Link to="/categories">
                        <button className="home-nav-button">Categories</button>
                    </Link>
                </div>

            </div>
        </div>
    );
};

export default HomePage;