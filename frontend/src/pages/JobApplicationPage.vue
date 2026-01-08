<script setup>

import { ref } from "vue";
import { useRouter } from "vue-router";
import { applyForJob } from "../api/services/job-apply";

const props = defineProps({
    
    id: String,
    required: true
    
})




const cv = ref(null);
const motivation = ref("");

const errors = ref({});

const onFileChange = (e) => {
    
    const file = e.target.files?.[0];
    errors.value.cv = null;

    if (!file) {
        cv.value = null;
        return;
    }

    // MIME type check
    if (file.type !== "application/pdf") {
        errors.value.cv = "Only PDF files are allowed.";
        cv.value = null;
        e.target.value = ""; // reset input
        return;
    }

    cv.value = file;

    return

};

const router = useRouter();

const goBack = () => router.back();


const validate = () => {
  errors.value = {};

  if (!cv.value) {
    errors.value.cv = "Please upload your CV.";
  }

  if (!motivation.value.trim()) {
    errors.value.motivation = "Motivation is required.";
  }

  return Object.keys(errors.value).length === 0;
};



const submitApplyForm = async () => {

    const isInputOk = validate();
    
    if(!isInputOk) return;

    const formData = new FormData();
    formData.append("job", props.id);
    formData.append("cv", cv.value);
    formData.append("motivation", motivation.value);
    
    const resp = await applyForJob(formData);

    if(resp === null){

        errors.value.resp = "Can't apply for the job. Check your cv file or motivation text";
    }
    else {

      addOrUpdateApplicationsData(resp); 
      goBack();
    
    }


}
</script>

<template>
  <form
    @submit.prevent="submitApplyForm"
    enctype="multipart/form-data"
    novalidate
  >
    <!-- Non-field errors -->
    

    <!-- CV -->
    <div class="mb-3">
      <label class="form-label">CV (PDF)</label>
      <input
        type="file"
        class="form-control"
        accept="application/pdf"
        @change="onFileChange"
      />
        <div v-if="errors.cv" class="text-danger small">
            {{ errors.cv }}
        </div>

    </div>

    <!-- Motivation -->
    <div class="mb-3">
      <label class="form-label">Motivation (optional)</label>
      <textarea
        class="form-control"
        rows="4"
        v-model="motivation"
      ></textarea>
      <div v-if="errors.motivation" class="text-danger small">
        {{ errors.motivation }}
      </div>
    </div>
    <div v-if="errors.resp" class="alert alert-danger">{{ errors.resp }} </div>
    <!-- Actions -->
    <div class="d-flex gap-2">
      <button class="btn btn-primary" type="submit">
        Submit application
      </button>

      <button
        type="button"
        class="btn btn-outline-secondary"
        @click="goBack"
      >
        Cancel
      </button>
    </div>
  </form>
</template>
