<template>
  <div class="window-wrapper">
    <div class="window-container">

      <aside class="sidebar">
        <div class="logo-placeholder">
          <div class="paratinda-logo">
            <img src="/src/components/icons/CSDC105.png" alt="ParaTinda Logo">
          </div>
          <div class="brand-text">
            <div class="logo-text">ParaTinda</div>
            <div class="logo-subtext">Store Management System</div>
          </div>
        </div>

                <nav class="nav-menu">
          <button class="nav-btn btn-back" @click="$router.push('/')">
            <span class="hide-on-mobile">← </span>Back
          </button>
          
          <button class="nav-btn btn-logout" @click="logout">Logout</button>
      </nav>
      </aside>

      <main class="content-area">
        <div class="form-wrapper">
          <h2 class="page-title">Add New Product</h2>
          
          <form class="form-container" @submit.prevent="submitProduct">
            <div class="input-group">
              <label>Product Name</label>
              <input v-model="form.name" type="text" placeholder="Enter product name" required>
            </div>

            <div class="row-group">
              <div class="input-group">
                <label>Price (₱)</label>
                <input v-model.number="form.price" type="number" step="0.01" placeholder="0.00" required>
              </div>
              <div class="input-group">
                <label>Stock Qty</label>
                <input v-model.number="form.stock" type="number" placeholder="0" required>
              </div>
            </div>

            <div class="input-group">
              <label>Category</label>
              <select v-model="form.category">
                <option value="GROCERY">GROCERY (Perishable)</option>
                <option value="GENERAL">GENERAL (Non-Perishable)</option>
              </select>
            </div>

            <div class="input-group dynamic-field" v-if="form.category === 'GROCERY'">
              <label>Expiration Date</label>
              <input v-model="form.detail_value" type="date" required>
            </div>
            <div class="input-group dynamic-field" v-else>
              <label>Warranty (Months)</label>
              <input v-model="form.detail_value" type="number" placeholder="e.g. 12" required>
            </div>

            <div v-if="feedback.message" :class="['feedback', feedback.type]">
              {{ feedback.message }}
            </div>

            <button type="submit" class="btn-submit mt-3">Add to Database</button>
          </form>
        </div>
      </main>

    </div>
  </div>
</template>

<script>
import { api } from '../api';

export default {
  data() {
    return {
      form: {
        name: '',
        price: null,
        stock: null,
        category: 'GROCERY',
        detail_value: ''
      },
      feedback: { message: '', type: '' }
    }
  },
  methods: {
    async submitProduct() {
      this.feedback = { message: '', type: '' };

      if (!this.form.name.trim()) {
        this.feedback = { message: 'Product name is required.', type: 'error' };
        return;
      }
      if (!this.form.price || this.form.price <= 0) {
        this.feedback = { message: 'Price must be greater than zero.', type: 'error' };
        return;
      }
      if (this.form.stock === null || this.form.stock < 0) {
        this.feedback = { message: 'Stock quantity must be zero or higher.', type: 'error' };
        return;
      }
      if (!this.form.detail_value || !this.form.detail_value.toString().trim()) {
        this.feedback = { message: 'Expiration date or warranty value is required.', type: 'error' };
        return;
      }

      try {
        const res = await api.post('/api/products', this.form);
        this.feedback = { message: res.data.message, type: 'success' };
        this.form = { name: '', price: null, stock: null, category: 'GROCERY', detail_value: '' };
      } catch (err) {
        const message = err.response?.data?.message || 'Failed to save to the backend.';
        this.feedback = { message, type: 'error' };
      }
    },
    logout() {
      this.$router.push('/login');
    }
  }
}
</script>

<style scoped>
.brand-text { display: flex; flex-direction: column; align-items: center; }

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
  width: 300px;
  background-color: #3b7b3b;
  color: #ffffff;
  position: relative;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center; 
  flex-shrink: 0;
}

.logo-placeholder { display: flex; flex-direction: column; align-items: center; text-align: center; margin-bottom: 40px; }
.paratinda-logo img { width: 200px; height: 100px; margin-bottom: 10px; }
.logo-text { font-size: 28px; font-weight: 800; margin: 0; letter-spacing: -0.5px; }
.logo-subtext { color: rgba(255, 255, 255, 0.8); font-weight: 700; text-transform: uppercase; letter-spacing: 0.15em; font-size: 10px; margin-top: 5px; }

.nav-menu { width: 80%; display: flex; flex-direction: column; gap: 10px; margin-top: 20px; }
.nav-btn {
  width: 100%; padding: 12px; border-radius: 6px; cursor: pointer; 
  font-family: inherit; font-size: 14px; font-weight: 600; transition: all 0.2s; border: none;
}
.btn-back { background-color: #a5aaaf; color: white; }
.btn-back:hover { background-color: #6c7685; }
.btn-logout { background-color: #dc3545; color: white; }
.btn-logout:hover { background-color: #c82333; }

.content-area { flex: 1; display: flex; justify-content: center; align-items: center; background-color: #f8f9fa; padding: 40px; }
.form-wrapper { width: 100%; max-width: 500px; background: white; padding: 40px; border-radius: 12px; box-shadow: 0 4px 20px rgba(0,0,0,0.05); }
.page-title { font-size: 24px; font-weight: 700; color: #112a11; margin-top: 0; margin-bottom: 30px; text-align: center; }

.form-container { display: flex; flex-direction: column; gap: 20px; }
.row-group { display: flex; gap: 15px; }
.input-group { display: flex; flex-direction: column; gap: 8px; flex: 1; }
.input-group label { font-size: 12px; font-weight: 700; color: #6a8c6a; letter-spacing: 0.05em; text-transform: uppercase; }
.input-group input, .input-group select { 
  padding: 12px; border: 1px solid #e0e0e0; border-radius: 6px; font-size: 14px; 
  font-family: inherit; transition: border-color 0.2s; outline: none;
}
.input-group input:focus, .input-group select:focus { border-color: #3b7b3b; }

.btn-submit { 
  background-color: #112a11; color: white; border: none; padding: 14px; 
  font-size: 15px; font-weight: 600; border-radius: 6px; cursor: pointer; transition: background 0.2s; 
}
.btn-submit:hover { background-color: #3b7b3b; }

.feedback { padding: 12px; font-size: 13px; font-weight: 500; border-radius: 6px; text-align: center; }
.success { background: #e6f4ea; color: #1e4620; border: 1px solid #cce8d6; }
.error { background: #fce8e6; color: #c5221f; border: 1px solid #fad2cf; }

@media (max-width: 992px) {
  .window-container { flex-direction: column; }
  .sidebar { width: 100%; padding: 15px 20px; flex-direction: row; justify-content: space-between; align-items: center; }
  
  .logo-placeholder { margin-bottom: 0; display: flex; flex-direction: row; align-items: center; gap: 10px; }
  .paratinda-logo img { width: 60px; height: 30px; margin-bottom: 0; }
  
  .brand-text { align-items: flex-start; }
  
  .logo-text { font-size: 18px; line-height: 1; }
  .logo-subtext { display: block; font-size: 9px; margin-top: 2px; }
  
  .nav-menu { width: auto; flex-direction: row; gap: 10px; margin-top: 0; }
  .nav-btn { padding: 8px 12px; font-size: 12px; }
  
  .content-area { padding: 20px; align-items: flex-start; }
  .form-wrapper { padding: 25px; }

  .hide-on-mobile { display: none; }
  
  .nav-btn { padding: 4px 12px; font-size: 12px; }  
}
</style>