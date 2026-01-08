<script setup>
import { getJobById } from '../api/services/jobs';
import { onMounted, ref } from 'vue';
import { useRouter } from 'vue-router';
import { isAdmin } from '../api/services/auth';
import { getApplications} from '../api/services/job-apply';

const props = defineProps({
    
    id: String,
    required: true
    
})

const job = ref({});
const hasApplied = ref(false); 

onMounted(async () => {

    const appliedJobs = await getApplications();
    hasApplied.value = appliedJobs.some(app => app.job == props.id);
    const resp = await getJobById(props.id);

    job.value = resp;

});

const router = useRouter();

const goToJobBoard = () => router.push('/');
const applyForJob = () => router.push(`/apply-job/${props.id}`)
    

</script>

<template>
  <div class="row justify-content-center">
    <div class="col-md-8">
      <h1 class="mb-3">Job details</h1>
        <button type="button" class="btn btn-primary mb-2" @click="goToJobBoard">
              Return to Job Board
        </button>
      <div class="card shadow-sm">
        <div class="card-body">
          <div class="mb-3">
            <div class="text-muted small">Job Title</div>
            <div class="fs-5 fw-semibold">{{ job.title }}</div>
          </div>

          <div class="mb-3">
            <div class="text-muted small">Description</div>
            <div style="white-space: pre-line;">{{ job.description }}</div>
          </div>

          <div class="row g-3 mb-3">
            <div class="col-sm-6">
              <div class="text-muted small">Location</div>
              <div>{{ job.location || "—" }}</div>
            </div>

            <div class="col-sm-6">
              <div class="text-muted small">Remote</div>
              <span class="badge text-bg-secondary">
                {{ job.is_remote ? "Yes" : "No" }}
              </span>
            </div>
          </div>

          <div class="row g-3 mb-4">
            <div class="col-sm-6">
              <div class="text-muted small">Job Type</div>
              <span class="badge text-bg-info">{{ job.job_type }}</span>
            </div>

            <div class="col-sm-6">
              <div class="text-muted small">Status</div>
              <span class="badge text-bg-warning">{{ job.status }}</span>
            </div>
          </div>

          <div class="mb-3" v-if="!isAdmin && hasApplied">
              <span class="badge text-bg-warning"> 
                      You already applied for this job
              </span>
          </div>
           <button
              v-if="!isAdmin && !hasApplied"
              type="button"
              class="btn btn-outline-success ms-auto"
              @click="applyForJob"
            >
              Apply
            </button>
        </div>
      </div>

    </div>
  </div>
</template>

