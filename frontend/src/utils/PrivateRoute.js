 // /frontend/src/utils/PrivateRoute.js

import { useContext } from 'react';
import { Navigate, Outlet } from 'react-router-dom';
import AuthContext from '../context/AuthContext';

const PrivateRoute = () => {
    let { user } = useContext(AuthContext); 
    
    // If the user object exists, allow them to view the page (<Outlet />)
    // If user is null (not logged in), redirect them to the /login page
    return user ? <Outlet /> : <Navigate to="/login" />;
};

export default PrivateRoute;