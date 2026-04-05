import { createRouter, createWebHistory } from 'vue-router'
// 1. Import your custom pages
import AddProduct from '../views/AddProduct.vue'
import AuthPortal from '../views/AuthPortal.vue'

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {
      path: '/',
      name: 'AddProduct',
      component: AddProduct // This makes Add Product the first page you see
    },
    {
      path: '/login',
      name: 'Login',
      component: AuthPortal
    }
    // Note: We removed HomeView and AboutView to keep your project clean for the midterm
  ],
})

export default router