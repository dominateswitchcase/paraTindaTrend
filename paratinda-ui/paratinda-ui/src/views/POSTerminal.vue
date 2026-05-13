<template>
  <div class="app-layout">
    <Sidebar />
    
    <main class="main-content">
      <div class="pos-container">
        <!-- Product Selection Section -->
        <section class="products-section">
          <div class="section-header">
            <h2>Point of Sale - Select Items to Sell</h2>
            <input 
              v-model="searchQuery" 
              type="text" 
              class="search-input"
              placeholder="Search products..."
            >
          </div>

          <div class="product-grid">
            <div 
              v-for="item in filteredProducts" 
              :key="item.id" 
              :class="['pos-card', { 'out-of-stock': item.stock === 0 }]"
              @click="selectProduct(item)"
            >
              <div class="card-image">
                <img v-if="item.image" :src="item.image" />
                <span v-else class="img-placeholder">📦</span>
              </div>
              <div class="card-info">
                <h4>{{ item.name }}</h4>
                <p class="price">₱ {{ item.price }}</p>
                <p class="stock-info">Stock: {{ item.stock }}</p>
                <button 
                  class="btn-add-to-cart"
                  :disabled="item.stock === 0"
                  @click.stop="addToCart(item)"
                >
                  {{ item.stock === 0 ? 'Out of Stock' : '+ Add' }}
                </button>
              </div>
            </div>

            <div v-if="filteredProducts.length === 0" class="empty-state">
              <p>No products found.</p>
            </div>
          </div>
        </section>

        <!-- Transaction Summary Section -->
        <aside class="transaction-sidebar">
          <div class="sidebar-header">
            <h3>Current Transaction</h3>
            <button class="btn-clear" @click="clearCart" v-if="cart.length > 0">Clear All</button>
          </div>

          <!-- Cart Items -->
          <div class="cart-items">
            <div v-if="cart.length === 0" class="empty-cart">
              <p>📭 No items selected</p>
            </div>

            <div v-for="item in cart" :key="item.id" class="cart-item">
              <div class="item-info">
                <h5>{{ item.name }}</h5>
                <p class="item-price">₱ {{ item.price }} × {{ item.quantity }}</p>
              </div>
              <div class="item-actions">
                <button class="btn-qty-dec" @click="decrementQty(item.id)">−</button>
                <span class="qty-display">{{ item.quantity }}</span>
                <button class="btn-qty-inc" @click="incrementQty(item.id)">+</button>
              </div>
              <div class="item-total">₱ {{ (item.price * item.quantity).toLocaleString(undefined, {minimumFractionDigits: 2}) }}</div>
              <button class="btn-remove" @click="removeFromCart(item.id)">🗑️</button>
            </div>
          </div>

          <!-- Summary -->
          <div class="transaction-summary">
            <div class="summary-row">
              <span>Subtotal:</span>
              <span>₱ {{ subtotal.toLocaleString(undefined, {minimumFractionDigits: 2}) }}</span>
            </div>
            <div class="summary-row">
              <span>Tax (12%):</span>
              <span>₱ {{ taxAmount.toLocaleString(undefined, {minimumFractionDigits: 2}) }}</span>
            </div>
            <div class="summary-row total">
              <span>TOTAL:</span>
              <span>₱ {{ total.toLocaleString(undefined, {minimumFractionDigits: 2}) }}</span>
            </div>
          </div>

          <!-- Feedback Message -->
          <div v-if="feedback.message" :class="['feedback', feedback.type]">
            {{ feedback.message }}
          </div>

          <!-- Checkout Button -->
          <button 
            class="btn-checkout" 
            @click="checkout"
            :disabled="cart.length === 0 || isProcessing"
          >
            {{ isProcessing ? 'Processing...' : '🛒 Check Out' }}
          </button>

          <!-- Cash Drawer -->
          <div class="cash-drawer-display">
            <label>CASH DRAWER</label>
            <span class="cash-amount">₱ {{ cashDrawer.toLocaleString(undefined, {minimumFractionDigits: 2}) }}</span>
          </div>
        </aside>
      </div>

      <!-- Payment Modal -->
      <div v-if="showPaymentModal" class="modal-overlay" @click.self="closePaymentModal">
        <div class="modal-content payment-modal">
          <div class="modal-header">
            <h3>Complete Payment</h3>
            <button class="btn-close" @click="closePaymentModal">✕</button>
          </div>

          <div class="payment-summary">
            <div class="summary-item">
              <span>Items:</span>
              <span>{{ cartItemCount }}</span>
            </div>
            <div class="summary-item">
              <span>Subtotal:</span>
              <span>₱ {{ subtotal.toLocaleString(undefined, {minimumFractionDigits: 2}) }}</span>
            </div>
            <div class="summary-item">
              <span>Tax (12%):</span>
              <span>₱ {{ taxAmount.toLocaleString(undefined, {minimumFractionDigits: 2}) }}</span>
            </div>
            <div class="summary-item total">
              <span>TOTAL DUE:</span>
              <span>₱ {{ total.toLocaleString(undefined, {minimumFractionDigits: 2}) }}</span>
            </div>
          </div>

          <div class="payment-method">
            <label>PAYMENT METHOD</label>
            <select v-model="paymentMethod" class="form-select">
              <option value="CASH">Cash</option>
              <option value="CARD">Card</option>
              <option value="CHECK">Check</option>
            </select>
          </div>

          <div v-if="paymentMethod === 'CASH'" class="input-group">
            <label>AMOUNT RECEIVED</label>
            <input
              v-model.number="amountReceived"
              type="number"
              class="form-input"
              placeholder="0.00"
              min="0"
              step="0.01"
            >
            <div v-if="amountReceived > 0" class="change-display">
              <p>Change: ₱ {{ change.toLocaleString(undefined, {minimumFractionDigits: 2}) }}</p>
            </div>
          </div>

          <div v-if="paymentFeedback.message" :class="['feedback', paymentFeedback.type]">
            {{ paymentFeedback.message }}
          </div>

          <div class="modal-actions">
            <button class="btn-cancel" @click="closePaymentModal">Cancel</button>
            <button 
              class="btn-confirm" 
              @click="completeTransaction"
              :disabled="!isPaymentValid"
            >
              Confirm Payment
            </button>
          </div>
        </div>
      </div>
    </main>
  </div>
</template>

<script>
import { ref, computed, reactive, onMounted } from 'vue'
import { api } from '../api'
import Sidebar from '../components/Sidebar.vue'

export default {
  name: 'POSTerminal',
  components: {
    Sidebar
  },
  setup() {
    const searchQuery = ref('')
    const cart = ref([])
    const showPaymentModal = ref(false)
    const isProcessing = ref(false)
    const cashDrawer = ref(5000.00)
    const paymentMethod = ref('CASH')
    const amountReceived = ref(0)

    const feedback = reactive({ message: '', type: '' })
    const paymentFeedback = reactive({ message: '', type: '' })

    const inventory = ref([
      { id: 1, name: 'Lucky Me Pancit Canton', price: 15, stock: 4, category: 'GROCERY', image: null },
      { id: 2, name: 'Coke 1.5L', price: 65, stock: 12, category: 'GENERAL', image: null },
      { id: 3, name: 'Bear Brand 150g', price: 55, stock: 2, category: 'GROCERY', image: null },
      { id: 4, name: 'Skyflakes 10s', price: 55, stock: 20, category: 'GENERAL', image: null },
      { id: 5, name: 'SafeGuard White', price: 42, stock: 8, category: 'GENERAL', image: null }
    ])

    const filteredProducts = computed(() => {
      if (!searchQuery.value) return inventory.value
      const q = searchQuery.value.toLowerCase()
      return inventory.value.filter(item => 
        item.name.toLowerCase().includes(q)
      )
    })

    const cartItemCount = computed(() => {
      return cart.value.reduce((sum, item) => sum + item.quantity, 0)
    })

    const subtotal = computed(() => {
      return cart.value.reduce((sum, item) => sum + (item.price * item.quantity), 0)
    })

    const taxAmount = computed(() => {
      return subtotal.value * 0.12 // 12% VAT
    })

    const total = computed(() => {
      return subtotal.value + taxAmount.value
    })

    const change = computed(() => {
      return Math.max(0, amountReceived.value - total.value)
    })

    const isPaymentValid = computed(() => {
      if (paymentMethod.value === 'CASH') {
        return amountReceived.value >= total.value
      }
      return true
    })

    const loadProducts = async () => {
      try {
        const response = await api.get('/api/products')
        inventory.value = response.data.products.map((item) => ({
          id: item.prod_id,
          name: item.name,
          price: item.price,
          stock: item.stock_qty,
          category: item.category,
          image: null
        }))
      } catch (err) {
        console.warn('Could not load backend products:', err)
      }
    }

    const selectProduct = (item) => {
      if (item.stock > 0) {
        addToCart(item)
      }
    }

    const addToCart = (item) => {
      const cartItem = cart.value.find(i => i.id === item.id)
      if (cartItem) {
        if (cartItem.quantity < item.stock) {
          cartItem.quantity++
        }
      } else {
        cart.value.push({
          id: item.id,
          name: item.name,
          price: item.price,
          quantity: 1
        })
      }
    }

    const removeFromCart = (itemId) => {
      cart.value = cart.value.filter(item => item.id !== itemId)
    }

    const incrementQty = (itemId) => {
      const item = cart.value.find(i => i.id === itemId)
      if (item) {
        const invItem = inventory.value.find(i => i.id === itemId)
        if (item.quantity < invItem.stock) {
          item.quantity++
        }
      }
    }

    const decrementQty = (itemId) => {
      const item = cart.value.find(i => i.id === itemId)
      if (item && item.quantity > 1) {
        item.quantity--
      }
    }

    const clearCart = () => {
      if (confirm('Clear all items from cart?')) {
        cart.value = []
      }
    }

    const checkout = () => {
      if (cart.value.length === 0) return
      amountReceived.value = 0
      paymentMethod.value = 'CASH'
      paymentFeedback.message = ''
      paymentFeedback.type = ''
      showPaymentModal.value = true
    }

    const closePaymentModal = () => {
      showPaymentModal.value = false
      amountReceived.value = 0
    }

    const completeTransaction = async () => {
      if (!isPaymentValid.value) {
        paymentFeedback.message = 'Insufficient payment amount.'
        paymentFeedback.type = 'error'
        return
      }

      isProcessing.value = true
      try {
        // Create transaction record
        const transactionItems = cart.value.map(item => ({
          prod_id: item.id,
          quantity: item.quantity,
          price_at_sale: item.price
        }))

        const response = await api.post('/api/transactions', {
          items: transactionItems,
          payment_method: paymentMethod.value,
          amount_paid: paymentMethod.value === 'CASH' ? amountReceived.value : total.value,
          total_amount: total.value,
          tax_amount: taxAmount.value
        })

        // Update cash drawer
        cashDrawer.value += total.value

        feedback.message = response.data.message || 'Transaction completed successfully!'
        feedback.type = 'success'

        // Clear cart and close modal
        cart.value = []
        showPaymentModal.value = false
        amountReceived.value = 0

        // Reload products to update stock
        await loadProducts()

        // Clear feedback after 3 seconds
        setTimeout(() => {
          feedback.message = ''
        }, 3000)
      } catch (err) {
        const message = err.response?.data?.message || 'Failed to complete transaction.'
        feedback.message = message
        feedback.type = 'error'
        console.error('Transaction error:', err)
      } finally {
        isProcessing.value = false
      }
    }

    onMounted(() => {
      loadProducts()
    })

    return {
      searchQuery,
      cart,
      showPaymentModal,
      isProcessing,
      cashDrawer,
      paymentMethod,
      amountReceived,
      feedback,
      paymentFeedback,
      inventory,
      filteredProducts,
      cartItemCount,
      subtotal,
      taxAmount,
      total,
      change,
      isPaymentValid,
      selectProduct,
      addToCart,
      removeFromCart,
      incrementQty,
      decrementQty,
      clearCart,
      checkout,
      closePaymentModal,
      completeTransaction
    }
  }
}
</script>

<style scoped>
/* Layout */
.app-layout {
  display: flex;
  height: 100vh;
  width: 100%;
  background: #f5f5f5;
}

.main-content {
  margin-left: 250px;
  flex-grow: 1;
  overflow: hidden;
}

.pos-container {
  display: flex;
  height: 100%;
  gap: 0;
}

/* Products Section */
.products-section {
  flex: 1;
  display: flex;
  flex-direction: column;
  overflow: hidden;
  background: white;
}

.section-header {
  padding: 20px 25px;
  border-bottom: 1px solid #ddd;
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 15px;
}

.section-header h2 {
  margin: 0;
  font-size: 20px;
  color: #333;
  white-space: nowrap;
}

.search-input {
  padding: 10px 15px;
  border: 1px solid #ddd;
  border-radius: 6px;
  font-size: 14px;
  width: 200px;
}

.search-input:focus {
  outline: none;
  border-color: #667eea;
  box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
}

.product-grid {
  flex: 1;
  overflow-y: auto;
  padding: 20px;
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(160px, 1fr));
  gap: 15px;
}

.pos-card {
  background: #f9f9f9;
  border-radius: 8px;
  overflow: hidden;
  cursor: pointer;
  transition: all 0.3s ease;
  border: 2px solid transparent;
}

.pos-card:hover {
  transform: translateY(-4px);
  border-color: #667eea;
  box-shadow: 0 6px 16px rgba(0, 0, 0, 0.1);
}

.pos-card.out-of-stock {
  opacity: 0.5;
  cursor: not-allowed;
}

.card-image {
  width: 100%;
  height: 120px;
  background: #f0f0f0;
  display: flex;
  align-items: center;
  justify-content: center;
  overflow: hidden;
}

.card-image img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.img-placeholder {
  font-size: 32px;
}

.card-info {
  padding: 12px;
}

.card-info h4 {
  margin: 0 0 6px 0;
  font-size: 13px;
  color: #333;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.price {
  margin: 0 0 4px 0;
  font-size: 14px;
  font-weight: bold;
  color: #27ae60;
}

.stock-info {
  margin: 0 0 8px 0;
  font-size: 11px;
  color: #999;
}

.btn-add-to-cart {
  width: 100%;
  padding: 6px;
  background: #667eea;
  border: none;
  border-radius: 4px;
  color: white;
  font-size: 11px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;
}

.btn-add-to-cart:hover:not(:disabled) {
  background: #764ba2;
}

.btn-add-to-cart:disabled {
  background: #ccc;
  cursor: not-allowed;
}

.empty-state {
  grid-column: 1 / -1;
  text-align: center;
  padding: 40px;
  color: #999;
}

/* Transaction Sidebar */
.transaction-sidebar {
  width: 300px;
  background: #f9f9f9;
  border-left: 1px solid #ddd;
  display: flex;
  flex-direction: column;
  overflow: hidden;
}

.sidebar-header {
  padding: 15px;
  border-bottom: 1px solid #ddd;
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.sidebar-header h3 {
  margin: 0;
  font-size: 16px;
}

.btn-clear {
  padding: 6px 12px;
  background: #e74c3c;
  border: none;
  border-radius: 4px;
  color: white;
  font-size: 11px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;
}

.btn-clear:hover {
  background: #c0392b;
}

/* Cart Items */
.cart-items {
  flex: 1;
  overflow-y: auto;
  padding: 10px;
}

.empty-cart {
  text-align: center;
  padding: 30px 10px;
  color: #999;
  font-size: 14px;
}

.cart-item {
  background: white;
  border-radius: 6px;
  padding: 10px;
  margin-bottom: 8px;
  border: 1px solid #ddd;
  font-size: 12px;
}

.item-info h5 {
  margin: 0 0 4px 0;
  font-size: 12px;
  color: #333;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.item-price {
  margin: 0 0 6px 0;
  color: #999;
  font-size: 11px;
}

.item-actions {
  display: flex;
  align-items: center;
  gap: 6px;
  margin-bottom: 6px;
}

.btn-qty-dec,
.btn-qty-inc {
  width: 24px;
  height: 24px;
  padding: 0;
  background: #667eea;
  border: none;
  border-radius: 4px;
  color: white;
  font-size: 12px;
  cursor: pointer;
  transition: all 0.3s ease;
}

.btn-qty-dec:hover,
.btn-qty-inc:hover {
  background: #764ba2;
}

.qty-display {
  width: 30px;
  text-align: center;
  font-weight: bold;
}

.item-total {
  font-weight: bold;
  color: #27ae60;
  margin-bottom: 6px;
}

.btn-remove {
  width: 100%;
  padding: 4px;
  background: #fee;
  border: 1px solid #ddd;
  border-radius: 4px;
  cursor: pointer;
  font-size: 11px;
  transition: all 0.3s ease;
}

.btn-remove:hover {
  background: #fdd;
}

/* Transaction Summary */
.transaction-summary {
  padding: 15px;
  border-top: 1px solid #ddd;
  border-bottom: 1px solid #ddd;
}

.summary-row {
  display: flex;
  justify-content: space-between;
  margin-bottom: 8px;
  font-size: 13px;
}

.summary-row.total {
  font-size: 16px;
  font-weight: bold;
  color: #333;
  border-top: 1px solid #ddd;
  padding-top: 8px;
  margin-top: 8px;
}

/* Feedback */
.feedback {
  margin: 10px 15px 0 15px;
  padding: 10px;
  border-radius: 4px;
  font-size: 12px;
}

.feedback.error {
  background: #ffe6e6;
  color: #c0392b;
}

.feedback.success {
  background: #e6ffe6;
  color: #27ae60;
}

/* Checkout Button */
.btn-checkout {
  margin: 10px 15px 0 15px;
  padding: 12px;
  background: linear-gradient(135deg, #27ae60 0%, #229954 100%);
  border: none;
  border-radius: 6px;
  color: white;
  font-size: 14px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;
}

.btn-checkout:hover:not(:disabled) {
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(39, 174, 96, 0.3);
}

.btn-checkout:disabled {
  background: #ccc;
  cursor: not-allowed;
}

/* Cash Drawer */
.cash-drawer-display {
  padding: 15px;
  border-top: 1px solid #ddd;
  text-align: center;
}

.cash-drawer-display label {
  display: block;
  font-size: 11px;
  color: #999;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.5px;
  margin-bottom: 4px;
}

.cash-amount {
  display: block;
  font-size: 18px;
  font-weight: bold;
  color: #27ae60;
}

/* Payment Modal */
.modal-overlay {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: rgba(0, 0, 0, 0.7);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 2000;
}

.modal-content {
  background: white;
  border-radius: 12px;
  padding: 30px;
  max-width: 450px;
  width: 90%;
  max-height: 90vh;
  overflow-y: auto;
  box-shadow: 0 10px 40px rgba(0, 0, 0, 0.3);
}

.payment-modal {
  max-width: 500px;
}

.modal-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
  padding-bottom: 15px;
  border-bottom: 2px solid #f0f0f0;
}

.modal-header h3 {
  margin: 0;
  font-size: 20px;
  color: #333;
}

.btn-close {
  background: none;
  border: none;
  font-size: 24px;
  cursor: pointer;
  color: #999;
}

/* Payment Summary */
.payment-summary {
  background: #f9f9f9;
  padding: 15px;
  border-radius: 8px;
  margin-bottom: 20px;
}

.summary-item {
  display: flex;
  justify-content: space-between;
  margin-bottom: 8px;
  font-size: 14px;
}

.summary-item.total {
  font-size: 16px;
  font-weight: bold;
  border-top: 1px solid #ddd;
  padding-top: 8px;
  margin-top: 8px;
  color: #333;
}

/* Payment Method & Input */
.payment-method {
  margin-bottom: 15px;
}

.payment-method label {
  display: block;
  font-size: 12px;
  font-weight: 700;
  color: #555;
  margin-bottom: 6px;
  text-transform: uppercase;
  letter-spacing: 0.5px;
}

.form-select,
.form-input {
  width: 100%;
  padding: 10px;
  border: 1px solid #ddd;
  border-radius: 6px;
  font-size: 14px;
  box-sizing: border-box;
}

.form-select:focus,
.form-input:focus {
  outline: none;
  border-color: #667eea;
  box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
}

.input-group {
  margin-bottom: 15px;
}

.input-group label {
  display: block;
  font-size: 12px;
  font-weight: 700;
  color: #555;
  margin-bottom: 6px;
  text-transform: uppercase;
}

.change-display {
  margin-top: 10px;
  padding: 10px;
  background: #e6ffe6;
  border-radius: 4px;
  font-size: 14px;
  font-weight: bold;
  color: #27ae60;
}

.change-display p {
  margin: 0;
}

/* Modal Actions */
.modal-actions {
  display: flex;
  gap: 10px;
  margin-top: 20px;
}

.btn-cancel,
.btn-confirm {
  flex: 1;
  padding: 12px;
  border: none;
  border-radius: 6px;
  font-size: 14px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;
}

.btn-cancel {
  background: #ddd;
  color: #333;
}

.btn-cancel:hover {
  background: #ccc;
}

.btn-confirm {
  background: linear-gradient(135deg, #27ae60 0%, #229954 100%);
  color: white;
}

.btn-confirm:hover:not(:disabled) {
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(39, 174, 96, 0.3);
}

.btn-confirm:disabled {
  background: #ccc;
  cursor: not-allowed;
}

/* Scrollbar */
.product-grid::-webkit-scrollbar,
.cart-items::-webkit-scrollbar,
.modal-content::-webkit-scrollbar {
  width: 8px;
}

.product-grid::-webkit-scrollbar-track,
.cart-items::-webkit-scrollbar-track,
.modal-content::-webkit-scrollbar-track {
  background: #f0f0f0;
}

.product-grid::-webkit-scrollbar-thumb,
.cart-items::-webkit-scrollbar-thumb,
.modal-content::-webkit-scrollbar-thumb {
  background: #ddd;
  border-radius: 4px;
}

.product-grid::-webkit-scrollbar-thumb:hover,
.cart-items::-webkit-scrollbar-thumb:hover,
.modal-content::-webkit-scrollbar-thumb:hover {
  background: #bbb;
}
</style>
