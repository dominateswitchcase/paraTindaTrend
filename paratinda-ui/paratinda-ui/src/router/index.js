import { createRouter, createWebHistory } from 'vue-router'
import App from '../App.vue'
import AddProduct from '../views/AddProduct.vue'

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {
      path: '/',
      name: 'Login',
      component: App
    },
    {
      path: '/add-product',
      name: 'AddProduct',
      component: AddProduct
    },
    {
      path: '/register',
      name: 'AddAccount',
      component: () => import('../views/AddAccount.vue')
    }
  ],
})

export default router