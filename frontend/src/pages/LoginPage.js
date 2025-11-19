// /frontend/src/pages/LoginPage.js

import React, { useContext } from 'react';
import AuthContext from '../context/AuthContext';

const LoginPage = () => {
    let { loginUser } = useContext(AuthContext);

    return (
        <div className="page-container">
            <div className="content-wrap">
                
                {/* Column 1: Logo and Title */}
                <div className="logo-column">
                    <h1 className="logo-title">SCAMOPEDIA</h1>
                    <p className="logo-subtitle">
                        Stay informed. Stay safe. Share scams in your area.
                    </p>
                </div>

                {/* Column 2: Login Form */}
                <div className="form-column">
                    <div className="form-container">
                        <form onSubmit={loginUser}> 
                            <input 
                                type="text" 
                                name="username" 
                                placeholder="Enter Username" 
                                required 
                                className="styled-input-login" 
                            />
                            
                            <input 
                                type="password" 
                                name="password" 
                                placeholder="Enter Password" 
                                required 
                                className="styled-input-login"
                            />
                            
                            <button type="submit" className="btn btn-login">
                                Log In
                            </button>
                        </form>
                    </div>
                </div>

            </div>
        </div>
    );
};

export default LoginPage;