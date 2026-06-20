<template>
  <div>
    <div v-if="isloggedIn">
      <h1 class="text-center mt-5">Company Dashboard</h1>
    </div>

    <div v-else>
      <Login
        v-if="!showRegister"
        @logged-in="handleLogin"
        @register-here="showRegister = true"
      />

      <CompRegForm
        v-else
        @registered="handleRegistration"
        @login-here="showRegister = false"
      />
    </div>
  </div>
</template>

<script>
import Login from '../components/auth/Login.vue'
import CompRegForm from '../components/auth/CompRegForm.vue'

export default {
  components: {
    Login,
    CompRegForm
  },

  data() {
    return {
      isloggedIn: !!localStorage.getItem("token"),
      showRegister: false
    }
  },

  methods: {
    handleRegistration() {
      this.showRegister = false
    },

    handleLogin() {
      this.isloggedIn = true
    }
  }
}
</script>