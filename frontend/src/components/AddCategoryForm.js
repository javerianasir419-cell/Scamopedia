// /frontend/src/components/AddCategoryForm.js

import React, { useState, useContext } from 'react';
import { api } from '../api';
import AuthContext from '../context/AuthContext';

const AddCategoryForm = ({ onCategoryAdded }) => {
    const [categoryName, setCategoryName] = useState('');
    const [loading, setLoading] = useState(false);
    const { authTokens } = useContext(AuthContext);

    const handleSubmit = async (e) => {
        e.preventDefault();
        setLoading(true);

        const payload = {
            name: categoryName,
        };

        try {
            // Use the correct 'create' path from api/urls.py
            const response = await api.post('/categories/create/', payload, { 
                headers: {
                    'Authorization': `Bearer ${authTokens.access}`,
                },
            });

            if (response.status === 201) {
                alert(`Category '${categoryName}' added successfully!`);
                setCategoryName('');
                onCategoryAdded(); // Trigger refresh in parent component
            }
        } catch (error) {
            console.error("Category submission failed:", error.response?.data || error.message);
            alert('Failed to add category. Check console for details.');
        } finally {
            setLoading(false);
        }
    };

    return (
        <div className="form-container-dark">
            <h2 className="form-title">Add a category</h2>
            
            <form onSubmit={handleSubmit} style={{ display: 'flex', gap: '10px' }}>
                <input 
                    type="text" 
                    placeholder="New category name" 
                    value={categoryName} 
                    onChange={(e) => setCategoryName(e.target.value)}
                    required
                    className="styled-input"
                    // Override margin from .styled-input for this flex layout
                    style={{ flexGrow: 1, marginBottom: '0' }} 
                />
                <button type="submit" disabled={loading} className="btn btn-primary">
                    {loading ? 'Adding...' : 'Add'}
                </button>
            </form>
        </div>
    );
};

export default AddCategoryForm;