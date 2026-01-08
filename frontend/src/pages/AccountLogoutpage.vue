<script setup>
import { onMounted } from 'vue'
import { useRouter} from 'vue-router'
import { logout } from '../api/services/auth'

const router = useRouter()

onMounted(() => {
  logout();
  router.push('/');
})
</script>

<template>
  <p>Logging out...</p>
</template>