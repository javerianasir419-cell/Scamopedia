// /frontend/src/pages/ScamEditPage.js

import React, { useState, useEffect, useContext } from 'react';
import { useParams, useNavigate, Link } from 'react-router-dom';
import AuthContext from '../context/AuthContext';
import { api } from '../api';

const ScamEditPage = () => {
    const { scamId } = useParams(); 
    const navigate = useNavigate();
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

    // Fetch both the specific scam and all available categories
    useEffect(() => {
        const fetchData = async () => {
            if (!authTokens) return;
            
            try {
                const scamResponse = await api.get(`/scams/${scamId}/`, {
                    headers: { 'Authorization': `Bearer ${authTokens.access}` },
                });
                const categoriesResponse = await api.get('/categories/', {
                    headers: { 'Authorization': `Bearer ${authTokens.access}` },
                });

                const scamData = scamResponse.data;
                
                // Format date from 'YYYY-MM-DDTHH:MM:SSZ' to 'YYYY-MM-DD'
                const formattedDate = scamData.scam_date ? new Date(scamData.scam_date).toISOString().split('T')[0] : '';
                
                setFormData({
                    title: scamData.title,
                    description: scamData.description,
                    scam_date: formattedDate,
                    location: scamData.location || '',
                    categories: scamData.categories.map(cat => cat.id), 
                });
                setAvailableCategories(categoriesResponse.data);

            } catch (error) {
                console.error("Failed to load data:", error);
                alert('Failed to load scam data.');
            }
        };

        fetchData();
    }, [authTokens, scamId]);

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
            await api.patch(`/scams/${scamId}/`, payload, {
                headers: { 'Authorization': `Bearer ${authTokens.access}` },
            });
            alert('Scam updated successfully!');
            navigate('/scams'); // Go back to the scams list

        } catch (error) {
            console.error("Failed to update scam:", error.response?.data);
            const errorData = error.response?.data || {};
            let errorMessage = 'Failed to update scam.\n\n';
            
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
                to="/scams" 
                className="header-link"
                style={{ textDecoration: 'none', display: 'block', marginBottom: '20px', fontSize: '1.1em' }}
            >
                &larr; Back to Scams
            </Link>

            <div className="form-container-dark" style={{ maxWidth: '600px', margin: '0 auto' }}>
                <h2 className="form-title">Edit Scam #{scamId}</h2>
                
                <form onSubmit={handleSubmit}>
                    <div className="input-group">
                        <label className="input-label">Title</label>
                        <input 
                            type="text" 
                            name="title" 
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
                            value={formData.description} 
                            onChange={handleChange}
                            required
                            rows="4"
                            className="styled-textarea"
                        ></textarea>
                    </div>
                    <div className="input-group"> 
                        <label className="input-label">Date</label>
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
                            {availableCategories.map(cat => (
                                <option key={cat.id} value={cat.id}>
                                    {cat.name}
                                </option>
                            ))}
                        </select>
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
                            onClick={() => navigate('/scams')}
                        >
                            Cancel
                        </button>
                    </div>
                </form>
            </div>
        </div>
    );
};

export default ScamEditPage;