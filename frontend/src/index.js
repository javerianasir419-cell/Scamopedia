// /frontend/src/index.js

import React from 'react';
import ReactDOM from 'react-dom/client';
import './index.css';
import App from './App';
// Import the provider
import { AuthProvider } from './context/AuthContext'; 
// Import for Routing
import { BrowserRouter } from 'react-router-dom';

const root = ReactDOM.createRoot(document.getElementById('root'));
root.render(
  <React.StrictMode>
    {/* Router is required for navigation hooks like useNavigate() */}
    <BrowserRouter> 
        {/* Wrap the entire App with AuthProvider */}
        <AuthProvider>
            <App />
        </AuthProvider>
    </BrowserRouter>
  </React.StrictMode>
);