<template>
  <div class="window-wrapper">
    <div class="window-container shadow">
      <aside class="sidebar">
        <div class="logo-placeholder">
          <div class="logo-text">ParaTinda</div>
          <div class="logo-subtext">Product Management</div>
        </div>
        <button class="btn-back" @click="$router.push('/dashboard')">← Back</button>
        <button class="btn-logout" @click="logout">Logout</button>
      </aside>

      <main class="content-area">
        <div class="header-title">Add New Product</div>
        
        <form class="form-container" @submit.prevent="submitProduct">
          <div class="input-group">
            <label>Product Name</label>
            <input v-model="form.name" type="text" placeholder="[Enter name]" required>
          </div>

          <div class="row-group">
            <div class="input-group">
              <label>Price (₱)</label>
              <input v-model.number="form.price" type="number" step="0.01" required>
            </div>
            <div class="input-group">
              <label>Stock Qty</label>
              <input v-model.number="form.stock" type="number" required>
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

          <button type="submit" class="btn-register mt-3">Add to Database</button>
        </form>
      </main>
    </div>
  </div>
</template>

<script>
import axios from 'axios';

export default {
  data() {
    return {
      form: {
        name: '',
        price: 0,
        stock: 0,
        category: 'GROCERY',
        detail_value: ''
      },
      feedback: { message: '', type: '' }
    }
  },
  methods: {
    async submitProduct() {
      try {
        const res = await axios.post('http://localhost:5000/api/products', this.form);
        this.feedback = { message: res.data.message, type: 'success' };
        // Reset form after success
        this.form = { name: '', price: 0, stock: 0, category: 'GROCERY', detail_value: '' };
      } catch (err) {
        this.feedback = { message: "Failed to save to Oracle.", type: 'error' };
      }
    },
    logout() {
      this.$router.push('/');
    }
  }
}
</script>

<style scoped>

.window-wrapper { background-color: #f0f0f0; height: 100vh; display: flex; justify-content: center; align-items: center; }
.window-container { width: 800px; height: 500px; background: #f0f0f0; border: 1px solid #ccc; display: flex; }
.sidebar { width: 220px; background: #f6f5e9; border-right: 1px solid #ccc; padding: 20px; display: flex; flex-direction: column; align-items: center; }
.logo-text { font-family: "Times New Roman"; font-size: 24px; color: #d39e00; font-weight: bold; }
.content-area { flex: 1; padding: 30px; }
.header-title { font-family: "Times New Roman"; font-size: 26px; border-bottom: 1px solid #ccc; margin-bottom: 20px; text-align: left; }
.form-container { display: flex; flex-direction: column; gap: 12px; }
.input-group { display: flex; flex-direction: column; gap: 4px; text-align: left; }
.input-group label { font-size: 12px; font-weight: bold; }
.input-group input, select { padding: 6px; border: 1px solid #a9a9a9; border-radius: 2px; }
.row-group { display: flex; gap: 15px; }
.btn-register { background: linear-gradient(180deg, #6cd988 0%, #48c774 100%); color: white; border: 1px solid #3ba85b; padding: 10px; font-weight: bold; cursor: pointer; }
.btn-back { margin-top: auto; background: #eee; border: 1px solid #999; width: 100%; padding: 5px; cursor: pointer; }
.btn-logout { margin-top: 10px; background: #f44336; color: white; border: 1px solid #d32f2f; width: 100%; padding: 5px; cursor: pointer; }
.feedback { padding: 8px; font-size: 12px; border-radius: 2px; margin-top: 10px; text-align: center; }
.success { background: #d4edda; color: #155724; }
.error { background: #f8d7da; color: #721c24; }
</style>