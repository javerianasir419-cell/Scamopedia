// /frontend/src/pages/UserEditPage.js

import React, { useState, useEffect, useContext } from 'react';
import { useParams, useNavigate, Link } from 'react-router-dom';
import AuthContext from '../context/AuthContext';
import { api } from '../api';

const UserEditPage = () => {
    const { userId } = useParams(); 
    const navigate = useNavigate();
    const { authTokens } = useContext(AuthContext);

    const [username, setUsername] = useState('');
    const [email, setEmail] = useState('');
    const [password, setPassword] = useState('');
    const [loading, setLoading] = useState(false);

    // Fetch existing user data when the page loads
    useEffect(() => {
        const fetchUser = async () => {
            try {
                const response = await api.get(`/users/${userId}/`, {
                    headers: {
                        'Authorization': `Bearer ${authTokens.access}`,
                    },
                });
                setUsername(response.data.username);
                setEmail(response.data.email);
            } catch (error) {
                console.error("Failed to fetch user data:", error);
                alert('Failed to load user data.');
            }
        };

        if (authTokens) {
            fetchUser();
        }
    }, [authTokens, userId]);

    // Handle the "Save" button click
    const handleSubmit = async (e) => {
        e.preventDefault();
        setLoading(true);

        const payload = {
            username: username,
            email: email,
        };

        // Only include the password in the payload if the user typed one
        if (password && password.trim() !== '') {
            payload.password = password;
        }

        try {
            await api.patch(`/users/${userId}/`, payload, {
                headers: {
                    'Authorization': `Bearer ${authTokens.access}`,
                },
            });

            alert('User updated successfully!');
            navigate('/users'); 

        } catch (error) {
            console.error("Failed to update user:", error.response?.data);
            const errorData = error.response?.data || {};
            let errorMessage = 'Failed to update user.\n\n';
            
            if (errorData.detail) {
                errorMessage += errorData.detail;
            } else {
                for (const key in errorData) {
                    errorMessage += `${key}: ${errorData[key][0]}\n`;
                }
            }

            alert(errorMessage);
        } finally {
            setLoading(false);
        }
    };

    return (
        <div className="list-page-container">
            
            <Link 
                to="/users" 
                className="header-link"
                style={{ textDecoration: 'none', display: 'block', marginBottom: '20px', fontSize: '1.1em' }}
            >
                &larr; Back to Users
            </Link>

            <div className="form-container-dark" style={{ maxWidth: '600px', margin: '0 auto' }}>
                <h2 className="form-title">Edit User #{userId}</h2>
                
                <form onSubmit={handleSubmit}>
                    <div className="input-group">
                        <label className="input-label">Username</label>
                        <input 
                            type="text" 
                            value={username} 
                            onChange={(e) => setUsername(e.target.value)}
                            required
                            className="styled-input"
                        />
                    </div>

                    <div className="input-group">
                        <label className="input-label">Email</label>
                        <input 
                            type="email" 
                            value={email} 
                            onChange={(e) => setEmail(e.target.value)}
                            required
                            className="styled-input"
                        />
                    </div>

                    <div className="input-group">
                        <label className="input-label">New Password</label>
                        <input 
                            type="password" 
                            placeholder="(leave blank to keep)" 
                            value={password} 
                            onChange={(e) => setPassword(e.target.value)}
                            className="styled-input"
                        />
                    </div>

                    <div style={{ marginTop: '20px', display: 'flex', gap: '10px' }}>
                        <button 
                            type="submit" 
                            className="btn btn-save"
                            disabled={loading}
                        >
                            {loading ? 'Saving...' : 'Save'}
                        </button>
                        <button 
                            type="button" 
                            className="btn btn-cancel"
                            onClick={() => navigate('/users')}
                        >
                            Cancel
                        </button>
                    </div>
                </form>
            </div>
        </div>
    );
};

export default UserEditPage;