// /frontend/src/pages/CategoriesPage.js

import React, { useState, useEffect, useContext } from 'react';
import AuthContext from '../context/AuthContext';
import { api } from '../api'; 
import AddCategoryForm from '../components/AddCategoryForm';

const CategoriesPage = () => {
    const [categories, setCategories] = useState([]);
    const { authTokens } = useContext(AuthContext);
    const [refreshKey, setRefreshKey] = useState(0); 
    const [deletingId, setDeletingId] = useState(null); 

    useEffect(() => {
        const getCategories = async () => {
            if (!authTokens) return; 
            try {
                const response = await api.get('/categories/', {
                    headers: { 'Authorization': `Bearer ${authTokens.access}` },
                });
                setCategories(response.data);
            } catch (error) {
                console.error("Error fetching categories:", error);
            }
        };
        getCategories();
    }, [authTokens, refreshKey]); 

    const handleCategoryAdded = () => {
        // This triggers the useEffect to re-fetch categories
        setRefreshKey(prev => prev + 1);
    };

    const handleDelete = async (categoryId) => {
        setDeletingId(categoryId);
        try {
            await api.delete(`/categories/${categoryId}/`, {
                headers: { 'Authorization': `Bearer ${authTokens.access}` },
            });
            setRefreshKey(prev => prev + 1); // Refresh list on success
        } catch (error) {
            console.error("Error deleting category:", error.response?.data);
            const errorData = error.response?.data || {};
            let errorMessage = 'Failed to delete category.\n\n';
            
            if (errorData.detail) {
                errorMessage += errorData.detail;
            } else {
                errorMessage += "An unknown error occurred. Check console.";
            }
            alert(errorMessage);
        } finally {
            setDeletingId(null);
        }
    };

    return (
        <div className="list-page-container">
            <h1 className="list-title">Categories</h1>
            
            <AddCategoryForm onCategoryAdded={handleCategoryAdded} />

            <div className="list-container">
                <h2 className="list-title">Available Categories</h2>
                
                <table className="data-table">
                    <thead>
                        <tr>
                            <th className="th-center">ID</th>
                            <th className="th-center">Category Name</th>
                            <th className="th-center">Actions</th>
                        </tr>
                    </thead>
                    <tbody>
                        {categories.map(category => (
                            <tr key={category.id}>
                                <td className="td-center">{category.id}</td>
                                <td className="td-center">{category.name}</td>
                                <td className="td-center">
                                    <button 
                                        onClick={() => handleDelete(category.id)}
                                        className="btn btn-delete"
                                        disabled={deletingId === category.id}
                                    >
                                        {deletingId === category.id ? '...' : 'Delete'}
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

export default CategoriesPage;