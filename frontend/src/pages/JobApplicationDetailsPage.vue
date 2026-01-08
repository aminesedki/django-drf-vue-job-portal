<script setup>
import { onMounted, ref } from 'vue';
import { useRouter } from 'vue-router';
import { getJobApplicationById } from '../api/services/job-apply';
import { formatDateTime } from '../functions';

const props = defineProps({
    
    id: String,
    required: true
    
})

const jobAppli = ref({});

onMounted(async () => {

    const resp = await getJobApplicationById(props.id);

    jobAppli.value = resp;

});

const router = useRouter();

const goToJobBoard = () => router.back();

</script>

<template>
  <div class="row justify-content-center">
    <div class="col-md-8">
      <h1 class="mb-3">Job Application details</h1>
         <button type="button" class="btn btn-primary mb-2" @click="goToJobBoard">
              Return to applied jobs list
            </button>

      <div class="card shadow-sm">
        <div class="card-body">
          <div class="mb-3">
            <div class="text-muted small">Job Title</div>
            <div class="fs-5 fw-semibold">{{ jobAppli.job_title }}</div>
          </div>

          <div class="mb-3">
            <div class="text-muted small">Motivation</div>
            <div style="white-space: pre-line;">{{ jobAppli.motivation }}</div>
          </div>

          <div class="mb-3">
            <div class="text-muted small">CV URL</div>
            <div>{{ jobAppli.cv_url }}</div>
          </div>
          
          <div class="mb-3">
            <div class="text-muted small">Status</div>
            <span class="badge text-bg-secondary">
                {{ jobAppli.status }}
              </span>
          </div>

          <div class="mb-3">
            <div class="text-muted small">Status</div>
            <span class="badge text-bg-secondary">
                {{ jobAppli.status }}
              </span>
          </div>

           <div class="mb-4">
              <div class="text-muted small">Applied at</div>
              <span class="badge text-bg-info">
                {{ formatDateTime(jobAppli.applied_at) }}
              </span>
            </div>
        </div>
      </div>

    </div>
  </div>
</template>

