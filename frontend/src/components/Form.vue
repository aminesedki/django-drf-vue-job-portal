<script setup>
import { ref } from 'vue';
import { useRouter } from 'vue-router';
import {login, register, setAccess} from '../api/services/auth';

const props = defineProps({
  path: {
    type: String,
    required: true, // ✅ REQUIRED
  },
  name: {
    type: String,
    required: true, // ✅ REQUIRED
  },
});

const email = ref('');
const username = ref('');
const password = ref('');
const errMsg = ref('');
const name = props.name === 'login' ? 'Login' : 'Register'
const btmBtnName = props.name === 'login' ? 'Register': 'Login'
const btmText = props.name === 'login' ? 'Don’t have an account?': 'Already have an account?'

const router = useRouter();

const handleBtmBtn = () => {
  if (props.name === 'login') router.push('/register');
  else router.push('/login');
};

const handleSubmit = async () => {

    try{

        if(props.name === 'login'){

            const data = await login(props.path, email.value, password.value);
            await setAccess(data.access, data.refresh, data.user);
            router.push('/')


        }else{
            
            await register(props.path, email.value, username.value, password.value);
            router.push('/login');
        
        }
    
    }catch(error){
        
        console.error(error);
        errMsg.value = 'Failed to login. Check your email and password';
    
    }
        
}

</script>



<template>

<div class="row justify-content-center">
  <div class="col-md-6 col-lg-4">
    <div class="card shadow-sm">
      <div class="card-body">
        <h4 class="text-center mb-4"> {{ name }}</h4>

        <form @submit.prevent="handleSubmit">

          <div class="mb-3">
            <label class="form-label">Email</label>
            <input
              type="email"
              name="email"
              placeholder="Email"
              class="form-control"
              v-model="email"
              required
            >
          </div>
          <div class="mb-3" v-if="name === 'Register'">
            <label class="form-label">Username</label>
            <input
              type="text"
              name="username"
              placeholder="Username"
              class="form-control"
              v-model="username"
              required
            >
          </div>
          <div class="mb-3">
            <label class="form-label">Password</label>
            <input
              type="password"
              name="password"
              placeholder="Password"
              class="form-control"
              v-model="password"
              required
            >
          </div>

       
            <div class="alert alert-danger" v-show="errMsg"> {{ errMsg  }} </div>
            <button type="submit" class="btn btn-primary w-100"> {{ name }}</button>
        
        </form>
        <p class="text-center mt-3 mb-0"> {{ btmText }} <button class="btn btn-link align-baseline" @click="handleBtmBtn"> {{ btmBtnName }}</button></p>
      </div>
    </div>
  </div>
</div>

</template>