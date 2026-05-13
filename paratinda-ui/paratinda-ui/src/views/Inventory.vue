<template>
  <div class="view-container">
    <header class="top-bar">
      <div class="search-container">
        <span class="search-icon">🔍</span>
        <input type="text" v-model="searchQuery" placeholder="Search products..." class="global-search">
      </div>
      <button class="btn-primary" @click="showAddModal = true">+ Add Product</button>
    </header>

    <div class="view-section">
      <div class="history-header">
        <h2>Inventory Management</h2>
      </div>

      <div class="portrait-grid">
        <div v-for="item in inventory" :key="item.id" class="portrait-card">
          <div class="card-image-box">
             <span class="img-placeholder">📦</span>
             <span class="stock-pill" :class="{ 'low': item.stock <= 5 }">{{ item.stock }} in stock</span>
          </div>
          <div class="card-details">
            <span class="cat-tag">{{ item.category }}</span>
            <h4>{{ item.name }}</h4>
            <p class="price">₱ {{ item.price }}</p>
            <button class="btn-view">View Details</button>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { ref } from 'vue'

export default {
  name: 'Inventory',
  setup() {
    const searchQuery = ref('')
    const showAddModal = ref(false)
    const inventory = ref([
      { id: 1, name: 'Lucky Me Pancit Canton', price: 15, stock: 4, category: 'GROCERY' },
      { id: 2, name: 'Coke 1.5L', price: 65, stock: 12, category: 'GENERAL' }
    ])

    // Fixed: Added missing returns for Inventory template
    return {
      searchQuery,
      showAddModal,
      inventory
    }
  }
}
</script>

<style scoped>
.view-container { width: 100%; display: flex; flex-direction: column; }
.top-bar { display: flex; justify-content: space-between; padding: 1rem 2rem; border-bottom: 4px solid var(--pt-yellow); align-items: center; }
.search-container { position: relative; width: 350px; }
.search-icon { position: absolute; left: 12px; top: 50%; transform: translateY(-50%); opacity: 0.5; }
.global-search { width: 100%; padding: 10px 10px 10px 35px; border: 1px solid #ddd; border-radius: 8px; }
.portrait-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(220px, 1fr)); gap: 25px; padding: 2rem; }
.portrait-card { background: white; border-radius: 15px; overflow: hidden; box-shadow: 0 4px 10px rgba(0,0,0,0.05); border: 1px solid #eee; }
.card-image-box { height: 140px; background: #f0f0f0; display: flex; align-items: center; justify-content: center; position: relative; }
.stock-pill { position: absolute; top: 10px; right: 10px; background: var(--pt-green); color: white; padding: 4px 8px; border-radius: 20px; font-size: 10px; }
.stock-pill.low { background: #ef4444; }
.card-details { padding: 15px; }
.price { font-weight: bold; color: var(--pt-green); font-size: 1.2rem; }
.btn-primary { background: var(--pt-green); color: white; border: none; padding: 10px 20px; border-radius: 8px; cursor: pointer; font-weight: bold; }
</style>