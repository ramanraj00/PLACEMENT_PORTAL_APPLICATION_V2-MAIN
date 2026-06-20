import { createRouter, createWebHistory } from 'vue-router'

import Home from '../views/Home.vue'
import AdminView from '../views/AdminView.vue'
import CompanyView from '../views/CompanyView.vue'
import StudentView from '../views/StudentView.vue'

const routes = [
  {
    path: '/',
    name: 'home',
    component: Home
  },
  {
    path: '/admin',
    name: 'admin',
    component: AdminView
  },
  {
    path: '/company',
    name: 'company',
    component: CompanyView
  },
  {
    path: '/student',
    name: 'student',
    component: StudentView
  },

  {
    path: '/:pathMatch(.*)*',
    name: 'NotFound',
    component: Home
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

export default router