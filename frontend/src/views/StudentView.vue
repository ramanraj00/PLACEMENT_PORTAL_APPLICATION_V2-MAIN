<template>
  <div>
    <div v-if="isloggedIn">
      <Dashboard />
    </div>

    <div v-else>
      <Login v-if="!showRegister" @logged-in="handleLogin" @register-here="showRegister = true" />
      <StuRegForm v-else @registered="handleRegistration" @login-here="showRegister = false" />
    </div>
  </div>
</template>

<script>
import Dashboard from '../components/student/Dashboard.vue'
import Login from '../components/auth/Login.vue'
import StuRegForm from '../components/auth/StuRegForm.vue'

export default {
  name: 'StudentView',
  components: {
    Login,
    StuRegForm,
    Dashboard,
  },
  data() {
    return {
     isloggedIn: !!localStorage.getItem("token"),
      showRegister: false,
    }
  },
  methods: {
    handleRegistration() {
      this.showRegister = false
      this.isloggedIn = true
    },
    handleLogin() {
      this.isloggedIn = true
    },
  },
}
</script>
