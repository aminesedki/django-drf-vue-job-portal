import api from '../axios'
import { useToast } from "vue-toastification";
import { ref } from "vue";


const toast = useToast();

export const getApplications = async () => {

    try{
      
        const { data } = await api.get('/api/jobs/applications/');
        return data;
    
    }catch(error){

        toast.error('Error while trying to fetch jobs applications.');
        return null;

    }

};

export const getJobApplicationById = async (id) => {

    try{
      
        const { data } = await api.get(`/api/jobs/applications/${id}/`);
        console.log(data);
        return data;
    
    }catch(error){

        toast.error('Error while trying to fetch job application.');
        return null;

    }

};

export const applyForJob = async (formData) => {

    try{
      
        const { data } = await api.post(
                                            '/api/jobs/applications/create/', 
                                            formData, 
                                            { headers: { "Content-Type": undefined } 
        });

        return data;
    
    }catch(error){

        toast.error('Error while trying to apply for the job.');
        return null;

    }

}

export const deleteApplication = async (id) => {

    try{
      
        await api.delete(`/api/jobs/applications/${id}/delete/`);
        return true;
    
    }catch(error){

        toast.error('Error while trying to delete job application.');
        return false;

    }

};