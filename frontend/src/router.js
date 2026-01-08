import { createMemoryHistory, createRouter } from 'vue-router'
import { useAuthGuard, clearStorage } from './api/services/protect-routes';

import JobBoardPage from './pages/JobBoardPage.vue';
import JobAddPage from './pages/JobAddPage.vue';
import JobDetailsPage from './pages/JobDetailsPage.vue';
import JobUpdatePage from './pages/JobUpdatePage.vue';
import JobApplicationPage from './pages/JobApplicationPage.vue';
import JobApplicationListPage from './pages/JobApplicationListPage.vue';
import JobApplicationDetailsPage from './pages/JobApplicationDetailsPage.vue';
import AccountLoginPage from './pages/AccountLoginPage.vue';
import AccountRegisterPage from './pages/AccountRegisterPage.vue';
import AccountLogoutpage from './pages/AccountLogoutpage.vue';


const { protectRoute } = useAuthGuard();

const routes = [
  { 
    path: '/register', 
    component: AccountRegisterPage,
    beforeEnter: clearStorage
  },
  { 
    path: '/login', 
    component: AccountLoginPage,
    beforeEnter: clearStorage
  },
  { 
    path: '/logout', 
    component: AccountLogoutpage,
    
  },
  { 
    path: '/', 
    component: JobBoardPage,
    beforeEnter: protectRoute 
  },
  { 
    path: '/job-create', 
    component: JobAddPage,
    beforeEnter: protectRoute 
  },
  { 
    path: '/job-details/:id', 
    component: JobDetailsPage,
    props: true,
    beforeEnter: protectRoute 
  },
  { 
    path: '/job-update/:id', 
    component: JobUpdatePage,
    props: true,
    beforeEnter: protectRoute 
  },
  { 
    path: '/apply-job/:id', 
    component: JobApplicationPage,
    props: true,
    beforeEnter: protectRoute 
  },
  { 
    path: '/applied-jobs', 
    component: JobApplicationListPage,
    props: true,
    beforeEnter: protectRoute 
  },
  { 
    path: '/applied-job-details/:id', 
    component: JobApplicationDetailsPage,
    props: true,
    beforeEnter: protectRoute 
  },
  

]

export const router = createRouter({
  history: createMemoryHistory(),
  routes,
})