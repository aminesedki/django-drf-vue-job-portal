<script setup>
import { onMounted, ref } from 'vue';
import { useRouter } from 'vue-router';
import { getJobById, updateJob } from '../api/services/jobs';

const props = defineProps({
    
    id: String,
    required: true
    
})

const title = ref('');
const description = ref('');
const location = ref('');
const remote = ref(false);
const jobType = ref('');
const jobStatus = ref('');

onMounted(async () => {

    const resp = await getJobById(props.id);

    title.value = resp.title;
    description.value = resp.description;
    location.value = resp.location;
    remote.value = resp.is_remote;
    jobType.value = resp.job_type;
    jobStatus.value = resp.status;


});
const router = useRouter();

const handleSubmit = async () => {

    const job = {
        
        title: title.value,
        description: description.value,
        location: location.value,
        is_remote: remote.value,
        job_type: jobType.value,
        status: jobStatus.value
    
    }

    const resp = await updateJob(props.id, job);

    router.push('/');
    
};

</script>

<template>
    <div class="row justify-content-center">
    <div class="col-md-8">
    <h1 class="mb-1">Create Job</h1>
      <div class="card shadow-sm">
        

        <div class="card-body">
          <form id="jobForm" @submit.prevent="handleSubmit">

            <!-- Job Title -->
            <div class="mb-3">
              <label class="form-label">Job Title</label>
              <input type="text" class="form-control" name="title" required v-model="title">
            </div>

            <!-- Description -->
            <div class="mb-3">
              <label class="form-label">Description</label>
              <textarea class="form-control" name="description" rows="4" required v-model="description"></textarea>
            </div>

            <!-- Location -->
            <div class="mb-3">
              <label class="form-label">Location</label>
              <input type="text" class="form-control" name="location" v-model="location">
            </div>

            <!-- Is Remote -->
            <div class="form-check mb-3">
              <input class="form-check-input" type="checkbox" name="is_remote" id="isRemote" v-model="remote">
              <label class="form-check-label" for="isRemote">
                Remote Job
              </label>
            </div>

            <!-- Job Type -->
            <div class="mb-3">
              <label class="form-label">Job Type</label>
              <select class="form-select" name="job_type" required v-model="jobType">
                <option value="">Select type</option>
                <option value="FULL_TIME">Full Time</option>
                <option value="PART_TIME">Part Time</option>
                <option value="CONTRACT">Contract</option>
                <option value="INTERNSHIP">Internship</option>
              </select>
            </div>

            <!-- Status -->
            <div class="mb-3">
              <label class="form-label">Status</label>
              <select class="form-select" name="status" required v-model="jobStatus">
                <option value="DRAFT">Draft</option>
                <option value="PUBLISHED">Published</option>
                <option value="CLOSED">Closed</option>
              </select>
            </div>

            <!-- Submit -->
            <div class="d-grid">
              <button type="submit" class="btn btn-primary">
                Update Job
              </button>
            </div>

          </form>
        </div>
      </div>

    </div>
  </div>
</template>