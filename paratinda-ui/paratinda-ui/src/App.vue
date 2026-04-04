// This is the main entry point of the application, serving as the authentication portal for admins.
// It features a sidebar with branding and a form for login and registration, providing feedback based on user actions.
//THIS IS THE START UP OF THE CODE

//FIX THE LAYOUT INTO FULL SCREEN


<template>
  <div class="window-wrapper">
    <div class="window-container">

      <aside class="sidebar">
        <div class="logo-placeholder">
          <div class="paratinda-logo">
              <img src="C:\Users\user\Documents\GitHub\paraTindaTrend\paratinda-ui\paratinda-ui\src\components\icons\CSDC105.png" alt="My Logo">
          </div>
          <div class="logo-text">ParaTinda</div>
          <div class="logo-subtext">Store Management System</div>
        </div>
      </aside>

      <main class="content-area">
        <div class="header-title">Admin Portal</div>

        <form class="form-container" @submit.prevent="handleAuth">

          <div class="input-group">
            <label>Username</label>
            <input 
              v-model="credentials.username"
              type="text"
              placeholder="Enter username"
              required
            />
          </div>

          <div class="input-group">
            <label>Password</label>
            <input 
              v-model="credentials.password"
              type="password"
              placeholder="Enter password"
              required
            />
          </div>

          <div v-if="feedback.message" :class="['feedback', feedback.type]">
            {{ feedback.message }}
          </div>

          <div class="button-group">
            <button type="button" class="btn-login" @click="submit(true)">
              Login
            </button>
            <button type="button" class="btn-register" @click="submit(false)">
              Register New Admin
            </button>
          </div>

        </form>
      </main>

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
      loading: false,
      credentials: {
        username: '',
        password: ''
      },
      feedback: {
        message: '',
        type: ''
      }
    };
  },

  methods: {
    async submit(mode) {
      this.isLogin = mode;
      await this.handleAuth();
    },

    async handleAuth() {
      this.feedback.message = '';

      // Validation
      if (!this.credentials.username || !this.credentials.password) {
        return this.setFeedback('All fields are required.', 'error');
      }

      this.loading = true;

      const endpoint = this.isLogin
        ? '/api/auth/login'
        : '/api/auth/register';

      try {
        const response = await axios.post(
          `http://localhost:5000${endpoint}`,
          this.credentials
        );

        this.setFeedback(response.data.message, 'success');

        // Clear inputs after success
        this.credentials.username = '';
        this.credentials.password = '';

        // Redirect if login
        if (this.isLogin) {
          setTimeout(() => {
            if (this.$router) {
              this.$router.push('/dashboard');
            }
          }, 1000);
        }

      } catch (error) {
        const msg =
          error.response && error.response.data
            ? error.response.data.message
            : 'Server connection failed.';

        this.setFeedback(msg, 'error');
      } finally {
        this.loading = false;
      }
    },

    setFeedback(msg, type) {
      this.feedback.message = msg;
      this.feedback.type = type;
    }
  }
};
</script>

<style scoped>

.paratinda-logo img {
  width: 200px;
  height: 100px;
  margin-bottom: 10px;
}
.window-container {
  width: 700px;
  height: 450px;
}
.window-wrapper {
  font-family: 'Segoe UI', Tahoma, sans-serif;
  position: absolute; 
  top: 0;
  left: 0;
  width: 100vw;       
  min-height: 100vh; 
  background-color: #ffffff;
  margin: 0;
  padding: 0;
  display: flex;
}

.window-container {
  display: flex;
  width: 100%;
  min-height: 100vh;
  flex-direction: row;   
}

.sidebar {
  width: 320px;
  background: #f6f5e9;
  border-right: 1px solid #ddd;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;       
  padding: 20px;
}

.content-area {
  flex: 1;             
  padding: 50px;
  display: flex;
  flex-direction: column;
  justify-content: center;
  background-color: #fff;
}

.form-container {
  max-width: 450px;      
  width: 100%;
  margin: 0 auto;       
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.header-title {
  font-size: 32px;
  font-weight: bold;
  color: #333;
  margin-bottom: 30px;
  border-bottom: 2px solid #f6f5e9;
  text-align: center;
}

.input-group {
  display: flex;
  flex-direction: column;
  gap: 8px;
  text-align: left;
}

.input-group input {
  width: 100%;
  padding: 12px;
  border: 1px solid #ccc;
  border-radius: 4px;
  box-sizing: border-box; 
}

@media (max-width: 992px) {
  .window-container {
    flex-direction: column; 
  }

  .sidebar {
    width: 100%;
    border-right: none;
    border-bottom: 1px solid #ddd;
    padding: 30px 0;
  }

  .content-area {
    padding: 30px 20px;
  }
}

.logo-text { font-size: 26px; font-weight: bold; color: #d39e00; }
.logo-subtext { font-size: 13px; color: #777; }
.button-group { display: flex; flex-direction: column; gap: 12px; margin-top: 10px;}
button { padding: 14px; border: none; cursor: pointer; font-weight: bold; color: white; border-radius: 4px; }
.btn-login { background: linear-gradient(to bottom, #5ba4e5, #3488d9); }
.btn-register { background: linear-gradient(to bottom, #6cd988, #48c774); }

.feedback { padding: 8px; font-size: 14px; text-align: center; border-radius: 4px; }
.success { background: #d4edda; color: #155724; border: 1px solid #c3e6cb; }
.error { background: #f8d7da; color: #721c24; border: 1px solid #f5c6cb; }
</style>