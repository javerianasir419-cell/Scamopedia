// /frontend/src/api.js

import axios from 'axios';

// IMPORTANT: Ensure this matches the port where your Django server is running!
// Your Django API base URL should include /api if you set it up that way.
const BASE_URL = 'http://127.0.0.1:8000/api'; 

export const api = axios.create({
    baseURL: BASE_URL,
    headers: {
        'Content-Type': 'application/json',
    },
});