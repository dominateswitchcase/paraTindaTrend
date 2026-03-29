<template>
  <div class="auth-container d-flex">
    <div class="sidebar p-4 text-center">
      <img src="@/assets/logo.png" alt="ParaTinda Logo" class="mb-2" />
      <h1 class="brand-name">PARATINDA</h1>
      <p class="brand-subtitle">Store Management System</p>
    </div>

    <div class="form-section p-5 flex-grow-1">
      <h2>Admin Portal</h2>
      <hr />

      <form @submit.prevent="handleAuth">
        <div class="mb-3 text-start">
          <label class="form-label">Username</label>
          <input 
            v-model="credentials.username" 
            type="text" 
            class="form-control" 
            placeholder="[Enter admin username]" 
            required 
          />
        </div>

        <div class="mb-3 text-start">
          <label class="form-label">Password</label>
          <input 
            v-model="credentials.password" 
            type="password" 
            class="form-control" 
            placeholder="[Enter password]" 
            required 
          />
        </div>

        <div v-if="feedback.message" :class="['alert', feedback.type]" role="alert">
          {{ feedback.message }}
        </div>

        <div class="d-grid gap-2">
          <button @click="isLogin = true" type="submit" class="btn btn-primary">Login</button>
          <button @click="isLogin = false" type="submit" class="btn btn-success">Register New Admin</button>
        </div>
      </form>
    </div>
  </div>
</template>

<script>
import axios from 'axios';

export default {
  data() {
    return {
      isLogin: true,
      credentials: { username: '', password: '' },
      feedback: { message: '', type: '' }
    };
  },
  methods: {
    async handleAuth() {
      // Basic Validation [Midterm Requirement]
      if (!this.credentials.username || !this.credentials.password) {
        this.setFeedback("Please fill in all fields.", "alert-danger");
        return;
      }

      const endpoint = this.isLogin ? '/api/auth/login' : '/api/auth/register';
      
      try {
        const response = await axios.post(`http://localhost:5000${endpoint}`, this.credentials);
        this.setFeedback(response.data.message, "alert-success");
        
        if (this.isLogin) {
          // Redirect to Dashboard after successful login [cite: 88]
          this.$router.push('/dashboard');
        }
      } catch (error) {
        const errorMsg = error.response?.data?.message || "Connection failed to Oracle DB.";
        this.setFeedback(errorMsg, "alert-danger");
      }
    },
    setFeedback(msg, type) {
      this.feedback = { message: msg, type: type };
    }
  }
};
</script>

<style scoped>
/* Matching the Mock UI Colors  */
.sidebar { background-color: #f4f6e1; width: 30%; height: 100vh; }
.btn-primary { background-color: #4a90e2; } /* Login Blue */
.btn-success { background-color: #5cb85c; } /* Register Green */
.brand-name { color: #2c3e50; font-weight: bold; }
</style>