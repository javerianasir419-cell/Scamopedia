// /frontend/src/App.js

import React, { useContext } from 'react'; 
import { Routes, Route } from 'react-router-dom';
import AuthContext from './context/AuthContext'; 

// Import Components
import Header from './components/Header';
import PrivateRoute from './utils/PrivateRoute'; 

// Import Pages
import HomePage from './pages/HomePage';
import LoginPage from './pages/LoginPage';
import RegisterPage from './pages/RegisterPage';
import UsersListPage from './pages/UsersListPage';
import UserEditPage from './pages/UserEditPage';
import ScamsPage from './pages/ScamsPage';
import ScamEditPage from './pages/ScamEditPage'; 
import CategoriesPage from './pages/CategoriesPage';

function App() {
    let { loading } = useContext(AuthContext); 

    if (loading) {
        // Use the new CSS class for the loading screen
        return (
            <div className="loading-container">
                <p>Checking authentication...</p>
            </div>
        );
    }

    return (
        <div className="App">
            <Header />
            
            <Routes>
                {/* Public Routes */}
                <Route path="/login" element={<LoginPage />} />
                <Route path="/register" element={<RegisterPage />} />
                
                {/* Private Routes */}
                <Route element={<PrivateRoute />}>
                    <Route path="/" element={<HomePage />} />
                    
                    <Route path="/users" element={<UsersListPage />} />
                    <Route path="/users/edit/:userId" element={<UserEditPage />} />
                    
                    <Route path="/scams" element={<ScamsPage />} />
                    <Route path="/scams/edit/:scamId" element={<ScamEditPage />} />
                    
                    <Route path="/categories" element={<CategoriesPage />} />
                </Route>
            </Routes>
        </div>
    );
}

export default App;