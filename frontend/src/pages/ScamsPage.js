// /frontend/src/pages/ScamsPage.js

import React, { useState, useEffect, useContext } from 'react';
import { Link } from 'react-router-dom';
import AuthContext from '../context/AuthContext';
import { api } from '../api'; 
import AddScamForm from '../components/AddScamForm';

const ScamsPage = () => {
    const [scams, setScams] = useState([]);
    const { authTokens } = useContext(AuthContext);
    const [refreshKey, setRefreshKey] = useState(0); 
    const [deletingId, setDeletingId] = useState(null); 

    useEffect(() => {
        const getScams = async () => {
            if (!authTokens) return; 
            try {
                const response = await api.get('/scams/', {
                    headers: { 'Authorization': `Bearer ${authTokens.access}` },
                });
                setScams(response.data);
            } catch (error) {
                console.error("Error fetching scams:", error);
            }
        };
        getScams();
    }, [authTokens, refreshKey]); 

    // Handle deleting a scam
    const handleDelete = async (scamId) => {
        setDeletingId(scamId);
        try {
            await api.delete(`/scams/${scamId}/`, {
                headers: { 'Authorization': `Bearer ${authTokens.access}` },
            });
            // Refresh the list after successful delete
            setRefreshKey(prev => prev + 1); 
        } catch (error) {
            console.error("Error deleting scam:", error);
            alert('Failed to delete scam.');
        } finally {
            setDeletingId(null);
        }
    };

    return (
        <div className="list-page-container">
            <h1 className="list-title">Scams</h1>
            
            <AddScamForm onScamAdded={() => setRefreshKey(prev => prev + 1)} />

            <div className="list-container">
                <h2 className="list-title">Existing scams</h2>
                
                <table className="data-table">
                    <thead>
                        <tr>
                            <th>ID</th>
                            <th>Title</th>
                            <th>Location</th>
                            <th>Date</th>
                            <th className="th-center">Actions</th>
                        </tr>
                    </thead>
                    <tbody>
                        {scams.length > 0 ? scams.map(scam => (
                            <tr key={scam.id}>
                                <td>{scam.id}</td>
                                <td>{scam.title}</td>
                                <td>{scam.location || 'N/A'}</td>
                                <td>{scam.scam_date ? new Date(scam.scam_date).toLocaleDateString() : 'N/A'}</td>
                                
                                <td className="td-center">
                                    <Link to={`/scams/edit/${scam.id}`}>
                                        <button className="btn btn-edit">Edit</button>
                                    </Link>
                                    <button 
                                        onClick={() => handleDelete(scam.id)}
                                        className="btn btn-delete"
                                        disabled={deletingId === scam.id}
                                    >
                                        {deletingId === scam.id ? '...' : 'Delete'}
                                    </button>
                                </td>
                            </tr>
                        )) : (
                            <tr>
                                <td colSpan="5" className="td-center" style={{ color: 'gray' }}>
                                    No scams reported yet.
                                </td>
                            </tr>
                        )}
                    </tbody>
                </table>
            </div>
        </div>
    );
};

export default ScamsPage;