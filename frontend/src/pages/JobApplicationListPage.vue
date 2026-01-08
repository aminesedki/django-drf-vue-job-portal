<script setup>

import { ref, onMounted } from 'vue';
import { useRouter } from 'vue-router';
import { isAdmin } from '../api/services/auth';
import { getApplications, deleteApplication } from '../api/services/job-apply';
import { formatDateTime } from '../functions';



const appliedJobs = ref([]);
const router = useRouter();

onMounted(async () => {

    appliedJobs.value = await getApplications();

})



const goToJobBoard = () => router.push('/');
// const goToAppliedJobs = () => { router.push('/job-create') };

const goToApplicationDetails = (id) => { router.push(`/applied-job-details/${id}`) };

const handleDeleteApplicationBtn = async (appId) => {

    if (!confirm("Delete this application?")) return;
    const deleted = await deleteApplication(appId);

    if(deleted){

        appliedJobs.value = appliedJobs.value.filter((app => app.id !== appId));
    }
    



};

</script>


<template>

<h1>Applied Jobs list</h1>    
<button type="button" class="btn btn-primary mb-2" @click="goToJobBoard">
              Return to Job Board
            </button>
<div class="card shadow-sm">
  <div class="card-body">
    <table id="jobsTable" class="table table-striped table-hover align-middle">
        <thead>
          <tr>
            <th>Job title</th>
            <th>CV URL</th>
            <th>Applied at</th>
            <th>Status</th>
            <th class="text-center">Actions</th>
          </tr>
        </thead>
        <tbody >
        
            <tr v-for="applied in appliedJobs" :key="applied.id">

              <td>{{ applied.job_title }}</td>
              <td>{{ applied.cv_url }}</td>
              <td>{{ formatDateTime(applied.applied_at) }}</td>
              <td>{{ applied.status}}</td>
              <td class="text-center">
                <button class="btn btn-sm btn-outline-info" @click="goToApplicationDetails(applied.id)">Details</button>
                <button class="btn btn-sm btn-outline-danger" v-if="!isAdmin" @click="handleDeleteApplicationBtn(applied.id)">Cancel application </button>
              </td>
            </tr>
            <tr v-if="appliedJobs.length === 0">
                <td colspan="5" class="text-center text-muted">
                    No applications found
                </td>
            </tr>
          </tbody>
        </table>
   
   </div>
</div>

</template>


