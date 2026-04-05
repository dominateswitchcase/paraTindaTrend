import { createRouter, createWebHistory } from 'vue-router'
// Importing your newly created views
import AuthPortal from '../views/AuthPortal.vue'
import AddProduct from '../views/AddProduct.vue'

const routes = [
  {
    path: '/',
    name: 'Login',
    component: AuthPortal, // Initial entry point 
  },
  {
    path: '/add-product',
    name: 'AddProduct',
    // This is your One Feature CRUD Page for the midterm [cite: 145]
    component: AddProduct,
  }
]

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes
})

export default router