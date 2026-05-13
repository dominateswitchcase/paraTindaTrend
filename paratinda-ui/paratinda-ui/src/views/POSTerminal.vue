<template>
  <div class="view-container">
    <div class="pos-wrapper">
      <!-- Product Selection Section -->
      <section class="products-section">
        <header class="top-bar">
          <h2>Point of Sale</h2>
          <div class="search-wrapper">
            <span class="search-icon">🔍</span>
            <input 
              v-model="searchQuery" 
              type="text" 
              class="search-input"
              placeholder="Search products..."
            >
          </div>
        </header>

        <div class="product-grid">
          <div 
            v-for="item in filteredProducts" 
            :key="item.id" 
            :class="['pos-card', { 'out-of-stock': item.stock === 0 }]"
            @click="addToCart(item)"
          >
            <div class="card-image">
              <img v-if="item.image" :src="item.image" />
              <span v-else class="img-placeholder">📦</span>
            </div>
            <div class="card-info">
              <span class="category-tag">{{ item.category }}</span>
              <h4>{{ item.name }}</h4>
              <p class="price">₱ {{ item.price.toFixed(2) }}</p>
              <div class="stock-status" :class="{ 'low': item.stock <= 5 }">
                Stock: {{ item.stock }}
              </div>
            </div>
          </div>

          <div v-if="filteredProducts.length === 0" class="empty-state">
            <p>No products found for "{{ searchQuery }}"</p>
          </div>
        </div>
      </section>

      <!-- Transaction Summary Sidebar -->
      <aside class="transaction-panel">
        <div class="panel-header">
          <h3>Current Order</h3>
          <button class="btn-clear" @click="cart = []" v-if="cart.length > 0">Clear All</button>
        </div>

        <div class="cart-list">
          <div v-if="cart.length === 0" class="empty-cart">
            <p>Your cart is empty</p>
          </div>

          <div v-for="item in cart" :key="item.id" class="cart-item">
            <div class="item-details">
              <h5>{{ item.name }}</h5>
              <p>₱ {{ item.price }} × {{ item.quantity }}</p>
            </div>
            <div class="item-controls">
              <button @click="updateQty(item.id, -1)">−</button>
              <span class="qty">{{ item.quantity }}</span>
              <button @click="updateQty(item.id, 1)">+</button>
            </div>
          </div>
        </div>

        <div class="checkout-footer">
          <div class="summary-line">
            <span>Total Amount:</span>
            <span class="total-price">₱ {{ total.toLocaleString(undefined, {minimumFractionDigits: 2}) }}</span>
          </div>
          <button 
            class="btn-checkout" 
            @click="checkout"
            :disabled="cart.length === 0"
          >
            🛒 Proceed to Checkout
          </button>
        </div>
      </aside>
    </div>
  </div>
</template>

<script>
import { ref, computed, onMounted } from 'vue'
import { api } from '../api'

export default {
  name: 'POSTerminal',
  // Sidebar removed from components to fix "Double Sidebar"
  setup() {
    const searchQuery = ref('')
    const cart = ref([])
    const inventory = ref([
      { id: 1, name: 'Lucky Me Pancit Canton', price: 15, stock: 4, category: 'GROCERY' },
      { id: 2, name: 'Coke 1.5L', price: 65, stock: 12, category: 'GENERAL' }
    ])

    const filteredProducts = computed(() => {
      if (!searchQuery.value) return inventory.value
      return inventory.value.filter(item => 
        item.name.toLowerCase().includes(searchQuery.value.toLowerCase())
      )
    })

    const total = computed(() => {
      return cart.value.reduce((sum, item) => sum + (item.price * item.quantity), 0) * 1.12
    })

    const addToCart = (item) => {
      if (item.stock === 0) return
      const existing = cart.value.find(i => i.id === item.id)
      if (existing) {
        if (existing.quantity < item.stock) existing.quantity++
      } else {
        cart.value.push({ ...item, quantity: 1 })
      }
    }

    const updateQty = (id, change) => {
      const item = cart.value.find(i => i.id === id)
      if (!item) return
      item.quantity += change
      if (item.quantity <= 0) {
        cart.value = cart.value.filter(i => i.id !== id)
      }
    }

    // CRITICAL: Everything used in template MUST be returned here
    return {
      searchQuery,
      cart,
      inventory,
      filteredProducts,
      total,
      addToCart,
      updateQty
    }
  }
}
</script>

<style scoped>
/* Adaptive Layout Fix */
.view-container {
  width: 100%;
  height: 100vh;
  display: flex;
  flex-direction: column;
}

.pos-wrapper {
  display: flex;
  flex: 1;
  overflow: hidden;
}

.products-section {
  flex: 1;
  display: flex;
  flex-direction: column;
  background: white;
}

.top-bar {
  padding: 20px;
  border-bottom: 4px solid var(--pt-yellow);
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.search-input {
  padding: 10px 15px;
  border: 1px solid #ddd;
  border-radius: 8px;
  width: 250px;
}

.product-grid {
  padding: 20px;
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(180px, 1fr));
  gap: 15px;
  overflow-y: auto;
}

.pos-card {
  border: 1px solid #eee;
  border-radius: 12px;
  padding: 10px;
  cursor: pointer;
  transition: transform 0.2s;
  background: #fdfdfd;
}

.pos-card:hover { transform: translateY(-3px); border-color: var(--pt-green); }

.transaction-panel {
  width: 350px;
  background: #f8fafc;
  border-left: 1px solid #e2e8f0;
  display: flex;
  flex-direction: column;
}

.checkout-footer {
  padding: 20px;
  background: white;
  border-top: 2px solid #eee;
}

.btn-checkout {
  width: 100%;
  padding: 15px;
  background: var(--pt-green);
  color: white;
  border: none;
  border-radius: 10px;
  font-weight: bold;
  cursor: pointer;
  margin-top: 15px;
}
</style>