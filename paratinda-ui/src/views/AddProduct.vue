<template>
  <div class="container mt-5">
    <div class="row justify-content-center">
      <div class="col-md-6">
        <div class="card">
          <div class="card-header bg-success text-white">
            <h5>Add New Product</h5>
          </div>
          <div class="card-body">
            <form @submit.prevent="submitForm">
              <div class="mb-3">
                <label for="name" class="form-label">Product Name</label>
                <input type="text" class="form-control" id="name" v-model="form.name" required>
              </div>
              <div class="mb-3">
                <label for="price" class="form-label">Price</label>
                <input type="number" step="0.01" class="form-control" id="price" v-model.number="form.price" required>
              </div>
              <div class="mb-3">
                <label for="stock" class="form-label">Stock Quantity</label>
                <input type="number" class="form-control" id="stock" v-model.number="form.stock" required>
              </div>
              <div class="mb-3">
                <label for="category" class="form-label">Category</label>
                <select class="form-control" id="category" v-model="form.category" required>
                  <option value="">Select Category</option>
                  <option value="GROCERY">Grocery</option>
                  <option value="GENERAL">General</option>
                </select>
              </div>
              <div v-if="form.category === 'GROCERY'" class="mb-3">
                <label for="expiration" class="form-label">Expiration Date</label>
                <input type="date" class="form-control" id="expiration" v-model="form.detail_value" required>
              </div>
              <div v-if="form.category === 'GENERAL'" class="mb-3">
                <label for="warranty" class="form-label">Warranty Months</label>
                <input type="number" class="form-control" id="warranty" v-model="form.detail_value" required>
              </div>
              <button type="submit" class="btn btn-success">Add Product</button>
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
  name: 'AddProduct',
  data() {
    return {
      form: {
        name: '',
        price: 0,
        stock: 0,
        category: '',
        detail_value: ''
      },
      message: '',
      messageType: ''
    };
  },
  methods: {
    async submitForm() {
      try {
        const response = await axios.post('/api/products', this.form);
        this.message = response.data.message;
        this.messageType = 'alert-success';
        this.form = { name: '', price: 0, stock: 0, category: '', detail_value: '' };
      } catch (error) {
        this.message = error.response?.data?.message || 'An error occurred';
        this.messageType = 'alert-danger';
      }
    }
  }
};
</script>

<style scoped>
</style>
