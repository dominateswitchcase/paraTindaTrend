<template>
  <div class="container mt-5">
    <div class="row justify-content-center">
      <div class="col-md-6">
        <div class="card">
          <div class="card-header">
            <ul class="nav nav-tabs card-header-tabs">
              <li class="nav-item">
                <a class="nav-link" :class="{ active: isLogin, 'text-primary': isLogin }" @click="toggleForm(true)" href="#">Login</a>
              </li>
              <li class="nav-item">
                <a class="nav-link" :class="{ active: !isLogin, 'text-success': !isLogin }" @click="toggleForm(false)" href="#">Register</a>
              </li>
            </ul>
          </div>
          <div class="card-body">
            <form @submit.prevent="submitForm">
              <div class="mb-3">
                <label for="username" class="form-label">Username</label>
                <input type="text" class="form-control" id="username" v-model="form.username" required>
              </div>
              <div class="mb-3">
                <label for="password" class="form-label">Password</label>
                <input type="password" class="form-control" id="password" v-model="form.password" required>
              </div>
              <button type="submit" class="btn" :class="isLogin ? 'btn-primary' : 'btn-success'">
                {{ isLogin ? 'Login' : 'Register' }}
              </button>
            </form>
            <div v-if="message" class="mt-3 alert" :class="messageType">
              {{ message }}
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import axios from 'axios';

export default {
  name: 'AuthPortal',
  data() {
    return {
      isLogin: true,
      form: {
        username: '',
        password: ''
      },
      message: '',
      messageType: ''
    };
  },
  methods: {
    toggleForm(isLogin) {
      this.isLogin = isLogin;
      this.message = '';
      this.form = { username: '', password: '' };
    },
    async submitForm() {
      const endpoint = this.isLogin ? '/api/auth/login' : '/api/auth/register';
      try {
        const response = await axios.post(endpoint, this.form);
        this.message = response.data.message;
        this.messageType = 'alert-success';
        if (this.isLogin) {
          // Handle successful login, e.g., redirect or store token
        }
      } catch (error) {
        this.message = error.response?.data?.message || 'An error occurred';
        this.messageType = 'alert-danger';
      }
    }
  }
};
</script>

<style scoped>
.window-container {
  width: 700px;
  height: 450px;
}
.nav-link.active {
  font-weight: bold;
}
</style>
