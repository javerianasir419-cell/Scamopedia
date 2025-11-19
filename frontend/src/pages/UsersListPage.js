// /frontend/src/pages/UsersListPage.js

import React, { useState, useEffect, useContext } from 'react';
import { Link } from 'react-router-dom';
import AuthContext from '../context/AuthContext';
import { api } from '../api'; 

const UsersListPage = () => {
    const [users, setUsers] = useState([]); 
    const { authTokens } = useContext(AuthContext); 
    const [deletingId, setDeletingId] = useState(null);

    // Fetch all users on component load
    useEffect(() => {
        const getUsers = async () => {
            if (!authTokens) return; 

            try {
                const response = await api.get('/users/', {
                    headers: {
                        'Authorization': `Bearer ${authTokens.access}`, 
                    },
                });
                if (response.status === 200) {
                    setUsers(response.data);
                }
            } catch (error) {
                console.error("Error fetching users:", error);
            }
        };
        getUsers();
    }, [authTokens]); // Run once on load

    // Handle deleting a user
    const handleDelete = async (userId) => {
        // We could add a window.confirm() here for safety
        // if (!window.confirm("Are you sure you want to delete this user?")) {
        //     return;
        // }
        
        setDeletingId(userId); // Show loading state on button

        try {
            await api.delete(`/users/${userId}/`, {
                headers: {
                    'Authorization': `Bearer ${authTokens.access}`, 
                },
            });

            // If API call is successful, remove the user from the list in the UI
            setUsers(prevUsers => prevUsers.filter(user => user.id !== userId));

        } catch (error) {
            console.error("Error deleting user:", error);
            alert('Failed to delete user.');
        } finally {
            setDeletingId(null); // Stop loading state
        }
    };

    return (
        <div className="list-page-container">
            <div className="list-container">
                <h2 className="list-title">Existing Users</h2>
                
                <table className="data-table">
                    <thead>
                        <tr>
                            <th>ID</th>
                            <th>Username</th>
                            <th>Email</th>
                            <th>Joined</th>
                            <th className="th-center">Actions</th> 
                        </tr>
                    </thead>
                    <tbody>
                        {users.map(user => (
                            <tr key={user.id}>
                                <td>{user.id}</td>
                                <td>{user.username}</td>
                                <td>{user.email}</td>
                                <td>{new Date(user.date_joined).toLocaleDateString()}</td>
                                
                                <td className="td-center">
                                    <Link to={`/users/edit/${user.id}`}>
                                        <button className="btn btn-edit">Edit</button>
                                    </Link>
                                    
                                    <button 
                                        onClick={() => handleDelete(user.id)}
                                        className="btn btn-delete"
                                        disabled={deletingId === user.id}
                                    >
                                        {deletingId === user.id ? '...' : 'Delete'}
                                    </button>
                                </td>
                            </tr>
                        ))}
                    </tbody>
                </table>
            </div>
        </div>
    );
};

export default UsersListPage;