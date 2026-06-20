<template>

<div v-if="isloggedIn">

  <div class="container mt-5">

    <div class="card p-5 shadow">

      <h1>
        Admin Dashboard
      </h1>

      <button
        class="btn btn-danger mt-3"
        @click="logout">

        Logout

      </button>

    </div>

  </div>

</div>

<div v-else>

  <AdminLogin
    @logged-in="handleLogin"
  />

</div>

</template>

<script>
import AdminLogin from '../components/auth/AdminLogin.vue'

export default{

  components:{
    AdminLogin
  },

  data(){
    return{
      isloggedIn: !!localStorage.getItem("token")
    }
  },

  methods:{

    handleLogin(){
      this.isloggedIn = true
    },

    logout(){
      localStorage.removeItem("token")
      location.reload()
    }

  }

}
</script>