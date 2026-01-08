import 'bootstrap/dist/css/bootstrap.css';
import 'bootstrap/dist/js/bootstrap.js';
import "vue-toastification/dist/index.css";

import { createApp } from 'vue'
import './style.css'
import App from './App.vue'
import { router } from './router';
import Toast from "vue-toastification";
import { TYPE, POSITION } from "vue-toastification";

const toastOptions = {
    type: TYPE.INFO,
    position: POSITION.TOP_RIGHT,
    timeout: false
};


const app = createApp(App);

app.use(Toast);
app.use(router);
app.mount('#app');
