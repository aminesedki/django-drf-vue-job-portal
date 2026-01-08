<script setup>
import { RouterLink } from 'vue-router';
import { isLoggedIn, profilEmail  } from '../api/services/auth';


</script>

<template>

<nav class="navbar navbar-expand-lg navbar-dark bg-dark">
  <div class="container">
    <RouterLink class="navbar-brand" to="/">
      JobPortal
    </RouterLink>

    <div class="collapse navbar-collapse">
      <ul class="navbar-nav ms-auto align-items-center">

        <li class="nav-item" v-if="!isLoggedIn">
          <RouterLink class="nav-link" to="/login">
            Login
          </RouterLink>
        </li>

        <li class="nav-item" v-if="!isLoggedIn">
          <RouterLink class="nav-link" to="/register">
            Register
          </RouterLink>
        </li>

        <li class="nav-item" v-if="isLoggedIn">
          <RouterLink class="nav-link" to="/logout">
            Logout ({{profilEmail }})
          </RouterLink>
        </li>

      </ul>
    </div>
  </div>
</nav>


</template>