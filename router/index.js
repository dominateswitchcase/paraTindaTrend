// src/router/index.js

const routes = [
  {
    path: '/',
    name: 'login',
    component: () => import('../views/AuthPortal.vue') // Your entry point [cite: 71]
  },
  {
    path: '/dashboard',
    name: 'Dashboard',
    // This tells the app what to load when this.$router.push('/dashboard') is called
    component: () => import('../views/InventoryDashboard.vue') [cite: 88, 109]
  }
]