import React, { createContext, useState, useEffect } from 'react';
import { api } from '../api'; 
import { jwtDecode } from 'jwt-decode'; 
import { useNavigate } from 'react-router-dom';

const AuthContext = createContext();

export default AuthContext;

export const AuthProvider = ({ children }) => {
    const navigate = useNavigate(); 
    
    const [authTokens, setAuthTokens] = useState(() => 
        localStorage.getItem('authTokens') ? JSON.parse(localStorage.getItem('authTokens')) : null
    );
    
    const [user, setUser] = useState(() => 
        localStorage.getItem('authTokens') ? jwtDecode(JSON.parse(localStorage.getItem('authTokens')).access) : null
    );
    
    const [loading, setLoading] = useState(true); 

    const updateToken = async () => {
        if (!authTokens) {
            setLoading(false); 
            return; 
        }
        try {
            const response = await api.post('/token/refresh/', { 
                refresh: authTokens.refresh 
            });
            if (response.status === 200) {
                const data = response.data;
                setAuthTokens(data);
                setUser(jwtDecode(data.access));
                localStorage.setItem('authTokens', JSON.stringify(data));
            } else {
                logoutUser();
            }
        } catch (error) {
            console.error("Token refresh failed:", error);
            logoutUser();
        } finally {
            if (loading) setLoading(false);
        }
    };
    
    const loginUser = async (e) => {
        e.preventDefault(); 
        setLoading(true); 
        try {
            const response = await api.post('/token/', {
                username: e.target.username.value,
                password: e.target.password.value
            }); 
            if (response.status === 200) {
                const data = response.data;
                setAuthTokens(data);
                setUser(jwtDecode(data.access));
                localStorage.setItem('authTokens', JSON.stringify(data));
                navigate('/');
            }
        } catch (error) {
            console.error("Login failed:", error.response?.data || error.message);
            alert('Login failed! Please check your username and password.'); 
        } finally {
            setLoading(false); 
        }
    };

    const registerUser = async (e) => {
        e.preventDefault(); 
        
        const credentials = {
            username: e.target.username.value,
            email: e.target.email.value, 
            password: e.target.password.value,
        };

        try {
            const response = await api.post('/users/register/', credentials);
            
            if (response.status === 201 || response.status === 200) {
                alert('Registration successful! Redirecting to login.');
                navigate('/login'); 
            } 
        } catch (error) {
            console.error("Registration failed:", error.response?.data);
            const errorData = error.response?.data || {};
            let errorMessage = 'Registration failed!\n\n';
            
            // Robustly check for specific field errors
            if (errorData.username) {
                const msg = Array.isArray(errorData.username) ? errorData.username[0] : errorData.username;
                errorMessage += `Username: ${msg}\n`;
            }
            if (errorData.email) {
                const msg = Array.isArray(errorData.email) ? errorData.email[0] : errorData.email;
                errorMessage += `Email: ${msg}\n`;
            }
            if (errorData.password) {
                const msg = Array.isArray(errorData.password) ? errorData.password[0] : errorData.password;
                errorMessage += `Password: ${msg}\n`;
            }
            if (errorData.detail) {
                errorMessage += errorData.detail;
            }
            
            // Fallback if no specific keys found
            if (!errorData.username && !errorData.email && !errorData.password && !errorData.detail) {
                 errorMessage += "An unknown error occurred. Check console for details.";
            }

            alert(errorMessage);
        }
    };

    const logoutUser = () => {
        setAuthTokens(null);
        setUser(null);
        localStorage.removeItem('authTokens'); 
        navigate('/login');
    };
    
    // Initial load check
    useEffect(() => {
        if (authTokens) {
            updateToken(); 
        } else {
            setLoading(false); 
        }
    }, []);

    // Interval check
    useEffect(() => {
        let interval = 1000 * 60 * 4; 
        let intervalId = setInterval(() => {
            if (authTokens) updateToken();
        }, interval);
        return () => clearInterval(intervalId);
    }, [authTokens]); 

    const contextData = {
        user,
        authTokens,
        loginUser,
        logoutUser,
        registerUser,
        loading 
    };

    return (
        <AuthContext.Provider value={contextData}>
            {children}
        </AuthContext.Provider>
    );
};