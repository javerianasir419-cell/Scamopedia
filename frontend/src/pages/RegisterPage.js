// /frontend/src/pages/RegisterPage.js

import React, { useContext } from 'react';
import AuthContext from '../context/AuthContext';
import { Link } from 'react-router-dom';

const RegisterPage = () => {
    let { registerUser } = useContext(AuthContext);

    return (
        <div className="page-container">
            <div className="content-wrap">
                
                {/* Column 1: Logo and Title */}
                <div className="logo-column">
                    <h1 className="logo-title">SCAMOPEDIA</h1>
                    <p className="logo-subtitle">
                        Create your account to stay informed and share scams.
                    </p>
                </div>

                {/* Column 2: Register Form */}
                <div className="form-column">
                    <div className="form-container">
                        <h2 style={{ color: 'white', textAlign: 'center', marginTop: 0 }}>Create Account</h2>
                        
                        <form onSubmit={registerUser}> 
                            <input 
                                type="text" 
                                name="username" 
                                placeholder="Enter Username" 
                                required 
                                className="styled-input-login"
                            />
                            
                            <input 
                                type="email" 
                                name="email" 
                                placeholder="Enter Email" 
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
                                Create Account
                            </button>
                        </form>
                        
                        <hr style={{ border: 'none', borderBottom: '1px solid #333', margin: '20px 0' }} />
                        
                        <Link to="/login" className="header-link" style={{ fontSize: '0.9em' }}>
                            Already have an account? Log In
                        </Link>

                    </div>
                </div>

            </div>
        </div>
    );
};

export default RegisterPage;