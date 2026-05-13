import { createRouter, createWebHistory } from 'vue-router'
import AuthPortal from '../views/AuthPortal.vue'
import Dashboard from '../views/Dashboard.vue'
import Inventory from '../views/Inventory.vue'
import POSTerminal from '../views/POSTerminal.vue'
import History from '../views/History.vue'
import AddProduct from '../views/AddProduct.vue'
import AddAccount from '../views/AddAccount.vue'

const routes = [
  {
    path: '/',
    redirect: '/dashboard'
  },
  {
    path: '/login',
    name: 'Login',
    component: AuthPortal
  },
  {
    path: '/dashboard',
    name: 'Dashboard',
    component: Dashboard
  },
  {
    path: '/inventory',
    name: 'Inventory',
    component: Inventory
  },
  {
    path: '/pos-terminal',
    name: 'POSTerminal',
    component: POSTerminal
  },
  {
    path: '/history',
    name: 'History',
    component: History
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