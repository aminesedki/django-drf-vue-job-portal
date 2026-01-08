import api from "../axios";
import { ref, computed } from "vue";
import { useToast } from "vue-toastification";
import { REFRESH_TOKEN, ACCESS_TOKEN, USER_PROFIL } from "../../constants";

const toast = useToast();


export const access = ref(localStorage.getItem(ACCESS_TOKEN));
export const user = ref(
  localStorage.getItem(USER_PROFIL)
    ? JSON.parse(localStorage.getItem(USER_PROFIL))
    : null
);


export const isLoggedIn = computed(() => !!access.value);
export const isAdmin = computed(() => !!user.value && user.value.role === 'ADMIN');
export const profilEmail = computed(() => user.value.email);

export async function register(path, email, username, password){

    const payload = {email: email, username: username, password: password};

    try{
      
      const { createdUser } = await api.post(path, payload);
      return createdUser;
    
    }catch(error){

      toast.error(`Error while trying to register with email: ${email}`);
      return null;

    }
}

export async function login(path, email, password){
    const payload = {email, password};
    try{
      
      const { data } = await api.post(path, payload);
      return data;
    
    }catch(error){

      toast.error(`Error while trying to login with email: ${email}`);
      return null;

    }
}


export const logout = () => {

  localStorage.removeItem(ACCESS_TOKEN);
  localStorage.removeItem(REFRESH_TOKEN);
  localStorage.removeItem(USER_PROFIL);
  access.value = null;
  user.value = null;

}

export const setAccess = async (token, refresh, userData) => {
  localStorage.setItem(ACCESS_TOKEN, token);
  localStorage.setItem(REFRESH_TOKEN, refresh);
  localStorage.setItem(USER_PROFIL, JSON.stringify(userData));

  
  access.value = token;
  user.value = userData;

}