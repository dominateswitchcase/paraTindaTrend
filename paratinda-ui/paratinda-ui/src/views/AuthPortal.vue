<template>
  <div class="container mt-5">
    <div class="card p-4 shadow">

      <h2 class="text-center mb-3">Admin Portal</h2>

      <form @submit.prevent="handleAuth">

        <!-- Username -->
        <input 
          v-model="credentials.username"
          class="form-control mb-2"
          placeholder="Username"
        >

        <!-- Password -->
        <input 
          v-model="credentials.password"
          type="password"
          class="form-control mb-3"
          placeholder="Password"
        >

        <!-- Feedback -->
        <div 
          v-if="feedback.message"
          :class="['alert', feedback.type === 'success' ? 'alert-success' : 'alert-danger']"
        >
          {{ feedback.message }}
        </div>

        <!-- Buttons -->
        <button 
          type="button"
          class="btn btn-primary w-100 mb-2"
          @click="submit(true)"
        >
          Login
        </button>

        <button 
          type="button"
          class="btn btn-success w-100"
          @click="submit(false)"
        >
          Register New Admin
        </button>

      </form>

    </div>
  </div>
</template>

<script>
import axios from 'axios'

export default {
  data() {
    return {
      isLogin: true,
      credentials: {
        username: '',
        password: ''
      },
      feedback: {
        message: '',
        type: '' // success | error
      }
    }
  },

  methods: {

    submit(mode) {
      this.isLogin = mode
      this.handleAuth()
    },

    async handleAuth() {

      // ✅ Validation
      if (!this.credentials.username || !this.credentials.password) {
        return this.setFeedback("Please fill in all fields.", "error")
      }

      const endpoint = this.isLogin ? 'login' : 'register'

      try {
        const response = await axios.post(
          `http://localhost:5000/api/auth/${endpoint}`,
          this.credentials
        )

        // ✅ Success
        this.setFeedback(response.data.message, "success")

        // Clear inputs
        this.credentials.username = ''
        this.credentials.password = ''

        // Redirect ONLY on login
        if (this.isLogin) {
          setTimeout(() => {
            this.$router.push('/add-product')
          }, 1000)
        }

      } catch (error) {
        const errorMsg =
          error.response?.data?.message ||
          "Connection failed to Flask/Oracle."

        this.setFeedback(errorMsg, "error")
      }
    },

    setFeedback(msg, type) {
      this.feedback.message = msg
      this.feedback.type = type
    }

  }
}
</script>