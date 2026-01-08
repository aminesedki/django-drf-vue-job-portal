<script setup>
import { ref, onMounted } from 'vue';
import { getJobs, deleteJobById } from '../api/services/jobs';
import { useRouter } from 'vue-router';
import { isAdmin } from '../api/services/auth';

const jobs = ref([]);
const router = useRouter();

const goToCreateJob = () => { router.push('/job-create') };
const goToAppliedJobs = () => { router.push('/applied-jobs') };
const goToJobDetails = (id) => { router.push(`/job-details/${id}`) };
const goToJobUpdate = (id) => { router.push(`/job-update/${id}`) };

const handleDeleteApplicationBtn = async (id) => {

    if (!confirm("Delete this job?")) return;
    const deleted = await deleteJobById(id);

    if(deleted){

        jobs.value = jobs.value.filter((job => job.id !== id));
    
    }
    



};

onMounted(async () => {
    const resp = await getJobs();
    jobs.value = resp;
})

</script>


<template>

<h1>Jobs list</h1>    
<button class="btn btn-primary mb-2" @click="goToCreateJob" v-if="isAdmin"> Create Job </button>
<button class="btn btn-primary mb-2" @click="goToAppliedJobs" v-if="!isAdmin"> Applied Jobs </button>
<div class="card shadow-sm">
  <div class="card-body">
    <table id="jobsTable" class="table table-striped table-hover align-middle">
        <thead>
          <tr>
            <th class="text-center">Title</th>
            <th class="text-center">Location</th>
            <th class="text-center">Type</th>
            <th class="text-center">Remote</th>
            <th class="text-center">Status</th>
            <th class="text-center">Actions</th>
          </tr>
          
        </thead>
        <tbody >
        
            <tr v-for="job in jobs" :key="job.id">

              <td class="text-center">{{ job.title }}</td>
              <td class="text-center">{{ job.location }}</td>
              <td class="text-center">{{ job.job_type }}</td>
              <td class="text-center">{{ job.is_remote ? 'Yes': 'No' }}</td>
              <td class="text-center">{{ job.status }}</td>
              <td class="text-center">
                <button class="btn btn-sm btn-outline-info" @click="goToJobDetails(job.id)">Details</button>
                <button class="btn btn-sm btn-outline-warning" @click="goToJobUpdate(job.id)" v-if="isAdmin">Edit</button>
                <button class="btn btn-sm btn-outline-danger" @click="handleDeleteApplicationBtn(job.id)" v-if="isAdmin">Delete</button>
              </td>
            </tr>
            <tr v-if="jobs.length === 0">
                <td colspan="6" class="text-center text-muted">
                    No job found
                </td>
            </tr>
        
          </tbody>
        </table>
   
   </div>
</div>

</template>


