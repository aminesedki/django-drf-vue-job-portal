import api from "../axios";
import { REFRESH_TOKEN, ACCESS_TOKEN } from "../../constants";
import { jwtDecode } from 'jwt-decode';


const refreshToken = async () => {
    
    const refresh = localStorage.getItem(REFRESH_TOKEN);
    try {
      const response = await api.post('/api/accounts/refresh/', { refresh });
      if (response.status === 200) {
        localStorage.setItem(ACCESS_TOKEN, response.data.access);
        return true;
      }
    } catch (err) {
      console.error('Refresh token failed:', err)
    }
    return false
};

const isTokenValid = async () => {
    const token = localStorage.getItem(ACCESS_TOKEN);
    if (!token) return false

    try {
      const decoded = jwtDecode(token)
      const now = Date.now() / 1000

      if (decoded.exp < now) {
        return await refreshToken();
      }

      return true
    } catch (err) {
      console.error('Token decode failed:', err)
      return false
    }
};

export const useAuthGuard = () => {

  const protectRoute = async (to, from, next) => {
    const valid = await isTokenValid()
    if (valid) {
      next()
    } else {
      next({ path: '/login' })
    }
  }

  return { protectRoute };
}

export const clearStorage = (to, from, next) => {
  localStorage.clear()
  next()
};
