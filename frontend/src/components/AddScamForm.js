// /frontend/src/components/AddScamForm.js

import React, { useState, useContext, useEffect } from 'react';
import AuthContext from '../context/AuthContext';
import { api } from '../api';

const AddScamForm = ({ onScamAdded }) => {
    const { authTokens } = useContext(AuthContext);
    const [formData, setFormData] = useState({
        title: '',
        description: '',
        scam_date: '',
        location: '',
        categories: [], 
    });
    const [availableCategories, setAvailableCategories] = useState([]);
    const [loading, setLoading] = useState(false);

    // Fetch available categories on component load
    useEffect(() => {
        const fetchCategories = async () => {
            if (!authTokens) return;
            try {
                const response = await api.get('/categories/', {
                    headers: { 'Authorization': `Bearer ${authTokens.access}` },
                });
                setAvailableCategories(response.data);
            } catch (error) {
                console.error("Error fetching categories:", error);
            }
        };
        fetchCategories();
    }, [authTokens]);

    // Handle standard input changes
    const handleChange = (e) => {
        setFormData({ ...formData, [e.target.name]: e.target.value });
    };
    
    // Handle multi-select changes
    const handleCategoryChange = (e) => {
        const options = e.target.options;
        const selectedValues = [];
        for (let i = 0; i < options.length; i++) {
            if (options[i].selected) {
                selectedValues.push(parseInt(options[i].value));
            }
        }
        setFormData({ ...formData, categories: selectedValues });
    };

    // Handle form submission
    const handleSubmit = async (e) => {
        e.preventDefault();
        setLoading(true);
        const payload = { ...formData, scam_date: formData.scam_date || null };

        try {
            const response = await api.post('/scams/', payload, {
                headers: { 'Authorization': `Bearer ${authTokens.access}` },
            });
            if (response.status === 201) {
                alert('Scam reported successfully!');
                setFormData({ title: '', description: '', scam_date: '', location: '', categories: [] });
                onScamAdded();
            }
        } catch (error) {
            console.error("Scam submission failed:", error.response?.data || error.message);
            alert('Failed to report scam. Check console for details.');
        } finally {
            setLoading(false);
        }
    };
    
    return (
        <div className="form-container-dark">
            <h2 className="form-title">Add a scam</h2>
            
            <form onSubmit={handleSubmit}>
                <div className="input-group">
                    <label className="input-label">Title</label>
                    <input 
                        type="text" 
                        name="title" 
                        placeholder="Short title" 
                        value={formData.title} 
                        onChange={handleChange}
                        required
                        className="styled-input" 
                    />
                </div>

                <div className="input-group">
                    <label className="input-label">Description</label>
                    <textarea 
                        name="description" 
                        placeholder="What happened?" 
                        value={formData.description} 
                        onChange={handleChange}
                        required
                        rows="4"
                        className="styled-textarea"
                    ></textarea>
                </div>
                
                <div className="input-group"> 
                    <label className="input-label">Scam date</label>
                    <input 
                        type="date" 
                        name="scam_date" 
                        value={formData.scam_date} 
                        onChange={handleChange}
                        required
                        className="styled-date-input" 
                    />
                </div>

                <div className="input-group">
                    <label className="input-label">Location</label>
                    <input 
                        type="text" 
                        name="location" 
                        placeholder="City, State/Province, Country or Zip" 
                        value={formData.location} 
                        onChange={handleChange}
                        className="styled-input"
                    />
                </div>

                <div className="input-group">
                    <label className="input-label">Categories (Ctrl/Cmd-click for multiple)</label>
                    <select 
                        name="categories"
                        multiple={true}
                        value={formData.categories.map(String)} 
                        onChange={handleCategoryChange}
                        className="styled-select-multi"
                    >
                        {availableCategories.length > 0 ? (
                            availableCategories.map(cat => (
                                <option key={cat.id} value={cat.id}>
                                    {cat.name}
                                </option>
                            ))
                        ) : (
                            <option disabled>Loading categories...</option>
                        )}
                    </select>
                </div>

                <button type="submit" className="btn btn-primary" style={{ marginTop: '10px' }} disabled={loading}>
                    {loading ? 'Submitting...' : 'Create scam'}
                </button>
            </form>
        </div>
    );
};

export default AddScamForm;