import axios from "axios";
import { ACCESS_TOKEN } from '../constants';
import { logout } from './services/auth';

const api = axios.create({
    baseURL : import.meta.env.VITE_API_BASE_URL,
    headers: { "Content-Type": "application/json" },
});

// request: attach token
api.interceptors.request.use(
    (config) => {

        const token = localStorage.getItem(ACCESS_TOKEN);
        if (token){
            config.headers.Authorization = `Bearer ${token}`;
        }
        
        return config
    },
    (error) => {
        return Promise.reject(rr.response?.data || error);
    }
);


export default api;


// response: handle expired token
api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      logout();               // ✅ clears reactive auth state => navbar refreshes
      router.push("/login");  // ✅ redirect
    }
    return Promise.reject(error.response?.data || error);
  }
);
