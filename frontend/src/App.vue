<script setup>
import NavBar from './components/NavBar.vue';
import { RouterView } from 'vue-router';
</script>

<template>
  <NavBar/>
  <main class="container my-4"> 
    <RouterView /> 
  </main>
</template>
