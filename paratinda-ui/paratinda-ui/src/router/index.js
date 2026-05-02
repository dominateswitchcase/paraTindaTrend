import { createRouter, createWebHistory } from 'vue-router'
import Demo from '../views/Demo.vue' 
import AuthPortal from '../views/AuthPortal.vue'
import AddProduct from '../views/AddProduct.vue'
import AddAccount from '../views/AddAccount.vue'

const routes = [
  {
    path: '/',
    name: 'Demo',
    component: Demo
  },
  {
    path: '/login',
    name: 'Login',
    component: AuthPortal
  },
  {
    path: '/add-product',
    name: 'AddProduct',
    component: AddProduct
  },
  {
    path: '/register',
    name: 'AddAccount',
    component: AddAccount
  }
]

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes
})

export default router