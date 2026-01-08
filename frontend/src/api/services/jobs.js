import api from '../axios'
import { useToast } from "vue-toastification";

const toast = useToast();

export const getJobs = async () => {

    try{
      
        const { data } = await api.get('api/jobs/');
        return data;
    
    }catch(error){

        toast.error('Error while trying to fetch jobs.');
        return null;

    }

};

export const getJobById = async (id) => {

    try{
      
        const { data } = await api.get(`api/jobs/${id}`);
        return data;
    
    }catch(error){

        toast.error(`Error while trying to fetch job with id: ${id}`);
        return null;

    }

}



export const createJob = async (job) => {

    try{
      
        const { data } = await api.post('/api/jobs/create/', job);
        return data;
    
    }catch(error){

        toast.error('Error while trying to create job.');
        return null;

    }

}

export const updateJob = async (id, job) => {

    try{
      
        const { data } = await api.put(`/api/jobs/${id}/update/`, job);
        return data;
    
    }catch(error){

        toast.error('Error while trying to update job.');
        return null;

    }

}

export const deleteJobById = async (id) => {

    try{
      
        const { data } = await api.delete(`/api/jobs/${id}/delete/`);
        toast.success('Job deleted successfullly.');
        return true;
    
    }catch(error){

        toast.error('Error while trying to delete a job.');
        return false;

    }

}


