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
          image: item.picture || null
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
          unit_price: item.price,
          subtotal: item.price * item.quantity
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
  min-height: 100vh;
  width: 100%;
  background: var(--bg);
}

.main-content {
  margin-left: 260px;
  flex: 1;
  overflow: hidden;
}

.pos-container {
  display: flex;
  gap: 24px;
  padding: 24px 28px 28px;
  box-sizing: border-box;
  min-height: calc(100vh - 28px);
}

/* Products Section */
.products-section {
  flex: 1;
  display: flex;
  flex-direction: column;
  overflow: hidden;
  background: var(--surface);
  border-radius: 24px;
  box-shadow: var(--shadow);
}

.section-header {
  padding: 24px 28px;
  border-bottom: 1px solid var(--border);
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 16px;
}

.section-header h2 {
  margin: 0;
  font-size: 22px;
  color: var(--text-primary);
  line-height: 1.2;
}

.search-input {
  padding: 14px 16px;
  border: 1px solid var(--border);
  border-radius: 16px;
  font-size: 14px;
  width: 220px;
  background: var(--surface-soft);
  color: var(--text-primary);
}

.search-input:focus {
  outline: none;
  border-color: var(--primary);
  box-shadow: 0 0 0 4px rgba(20, 184, 166, 0.12);
  background: var(--surface);
}

.product-grid {
  flex: 1;
  overflow-y: auto;
  padding: 24px 24px 20px;
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(200px, 1fr));
  gap: 20px;
}

.pos-card {
  background: var(--surface-soft);
  border-radius: 24px;
  overflow: hidden;
  cursor: pointer;
  transition: transform 0.3s ease, box-shadow 0.3s ease, border-color 0.3s ease;
  border: 1px solid transparent;
}

.pos-card:hover {
  transform: translateY(-4px);
  border-color: rgba(15, 118, 110, 0.16);
  box-shadow: 0 18px 40px rgba(15, 118, 110, 0.12);
}

.pos-card.out-of-stock {
  opacity: 0.75;
  cursor: not-allowed;
}

.card-image {
  width: 100%;
  height: 160px;
  background: #eafdfb;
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
  font-size: 40px;
}

.card-info {
  padding: 18px 18px 22px;
}

.card-info h4 {
  margin: 0 0 10px 0;
  font-size: 16px;
  color: var(--text-primary);
  line-height: 1.35;
  min-height: 3.4em;
}

.price {
  margin: 0 0 8px 0;
  font-size: 15px;
  font-weight: 700;
  color: var(--success);
}

.stock-info {
  margin: 0 0 14px 0;
  font-size: 12px;
  color: var(--text-secondary);
}

.btn-add-to-cart {
  width: 100%;
  padding: 12px 14px;
  background: linear-gradient(135deg, var(--primary) 0%, var(--primary-light) 100%);
  border: none;
  border-radius: 16px;
  color: white;
  font-size: 14px;
  font-weight: 700;
  cursor: pointer;
  transition: transform 0.25s ease, box-shadow 0.25s ease;
}

.btn-add-to-cart:hover:not(:disabled) {
  transform: translateY(-2px);
  box-shadow: 0 14px 28px rgba(15, 118, 110, 0.18);
}

.btn-add-to-cart:disabled {
  background: #cbd5e1;
  cursor: not-allowed;
}

.empty-state {
  grid-column: 1 / -1;
  text-align: center;
  padding: 60px 20px;
  color: var(--text-secondary);
}

/* Transaction Sidebar */
.transaction-sidebar {
  width: 360px;
  background: var(--surface);
  border-radius: 24px;
  border: 1px solid var(--border);
  display: flex;
  flex-direction: column;
  overflow: hidden;
  box-shadow: var(--shadow);
}

.sidebar-header {
  padding: 22px 22px 16px;
  border-bottom: 1px solid var(--border);
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 12px;
}

.sidebar-header h3 {
  margin: 0;
  font-size: 18px;
  color: var(--text-primary);
}

.btn-clear {
  padding: 10px 16px;
  background: var(--danger);
  border: none;
  border-radius: 14px;
  color: white;
  font-size: 13px;
  font-weight: 700;
  cursor: pointer;
  transition: transform 0.25s ease, box-shadow 0.25s ease;
}

.btn-clear:hover {
  transform: translateY(-2px);
  box-shadow: 0 14px 24px rgba(239, 68, 68, 0.18);
}

/* Cart Items */
.cart-items {
  flex: 1;
  overflow-y: auto;
  padding: 18px 18px 12px;
}

.empty-cart {
  text-align: center;
  padding: 40px 10px;
  color: var(--text-secondary);
  font-size: 14px;
}

.cart-item {
  background: var(--surface-soft);
  border-radius: 18px;
  padding: 16px;
  margin-bottom: 14px;
  border: 1px solid transparent;
}

.item-info h5 {
  margin: 0 0 6px 0;
  font-size: 14px;
  color: var(--text-primary);
  line-height: 1.3;
}

.item-price {
  margin: 0 0 10px 0;
  color: var(--text-secondary);
  font-size: 13px;
}

.item-actions {
  display: flex;
  align-items: center;
  gap: 8px;
  margin-bottom: 12px;
}

.btn-qty-dec,
.btn-qty-inc {
  width: 34px;
  height: 34px;
  padding: 0;
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: 12px;
  color: var(--text-primary);
  font-size: 16px;
  cursor: pointer;
  transition: all 0.25s ease;
}

.btn-qty-dec:hover,
.btn-qty-inc:hover {
  background: var(--surface-soft);
}

.qty-display {
  width: 36px;
  text-align: center;
  font-weight: 700;
  color: var(--text-primary);
}

.item-total {
  font-weight: 700;
  color: var(--success);
  margin-bottom: 10px;
}

.btn-remove {
  width: 100%;
  padding: 10px;
  background: rgba(239, 68, 68, 0.08);
  border: 1px solid rgba(239, 68, 68, 0.18);
  border-radius: 14px;
  cursor: pointer;
  font-size: 13px;
  color: var(--danger);
  transition: all 0.25s ease;
}

.btn-remove:hover {
  background: rgba(239, 68, 68, 0.16);
}

/* Transaction Summary */
.transaction-summary {
  padding: 20px 22px;
  border-top: 1px solid var(--border);
  border-bottom: 1px solid var(--border);
  display: grid;
  gap: 10px;
}

.summary-row {
  display: flex;
  justify-content: space-between;
  font-size: 14px;
  color: var(--text-secondary);
}

.summary-row.total {
  font-size: 16px;
  font-weight: 700;
  color: var(--text-primary);
  border-top: 1px solid var(--border);
  padding-top: 10px;
}

/* Feedback */
.feedback {
  margin: 14px 22px 0 22px;
  padding: 14px 16px;
  border-radius: 16px;
  font-size: 13px;
}

.feedback.error {
  background: #ffe6e6;
  color: #b91c1c;
}

.feedback.success {
  background: #e6ffe6;
  color: #047857;
}

/* Checkout Button */
.btn-checkout {
  margin: 14px 22px 0 22px;
  padding: 14px 16px;
  background: linear-gradient(135deg, var(--success) 0%, #059669 100%);
  border: none;
  border-radius: 16px;
  color: white;
  font-size: 15px;
  font-weight: 700;
  cursor: pointer;
  transition: transform 0.25s ease, box-shadow 0.25s ease;
}

.btn-checkout:hover:not(:disabled) {
  transform: translateY(-2px);
  box-shadow: 0 16px 30px rgba(16, 185, 129, 0.18);
}

.btn-checkout:disabled {
  background: #cbd5e1;
  cursor: not-allowed;
}

/* Cash Drawer */
.cash-drawer-display {
  padding: 20px 22px 24px;
  text-align: center;
}

.cash-drawer-display label {
  display: block;
  font-size: 12px;
  color: var(--text-secondary);
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.08em;
  margin-bottom: 6px;
}

.cash-amount {
  display: block;
  font-size: 20px;
  font-weight: 700;
  color: var(--success);
}

/* Payment Modal */
.modal-overlay {
  position: fixed;
  inset: 0;
  background: rgba(15, 23, 42, 0.6);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 2000;
}

.modal-content {
  background: var(--surface);
  border-radius: 24px;
  padding: 32px;
  max-width: 520px;
  width: min(92%, 520px);
  max-height: 90vh;
  overflow-y: auto;
  box-shadow: 0 26px 80px rgba(15, 118, 110, 0.16);
}

.payment-modal {
  max-width: 520px;
}

.modal-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 24px;
  padding-bottom: 16px;
  border-bottom: 1px solid var(--border);
}

.modal-header h3 {
  margin: 0;
  font-size: 22px;
  color: var(--text-primary);
}

.btn-close {
  background: none;
  border: none;
  font-size: 24px;
  cursor: pointer;
  color: var(--text-secondary);
}

/* Payment Summary */
.payment-summary {
  background: var(--surface-soft);
  padding: 20px;
  border-radius: 20px;
  margin-bottom: 22px;
}

.summary-item {
  display: flex;
  justify-content: space-between;
  margin-bottom: 10px;
  font-size: 14px;
  color: var(--text-secondary);
}

.summary-item.total {
  font-size: 16px;
  font-weight: 700;
  color: var(--text-primary);
  border-top: 1px solid var(--border);
  padding-top: 12px;
  margin-top: 12px;
}

/* Payment Method & Input */
.payment-method {
  margin-bottom: 18px;
}

.payment-method label,
.input-group label {
  display: block;
  font-size: 12px;
  font-weight: 700;
  color: var(--text-primary);
  margin-bottom: 8px;
  text-transform: uppercase;
  letter-spacing: 0.08em;
}

.form-select,
.form-input {
  width: 100%;
  padding: 14px 16px;
  border: 1px solid var(--border);
  border-radius: 16px;
  font-size: 14px;
  box-sizing: border-box;
  background: var(--surface-soft);
  color: var(--text-primary);
}

.form-select:focus,
.form-input:focus {
  outline: none;
  border-color: var(--primary);
  box-shadow: 0 0 0 4px rgba(20, 184, 166, 0.12);
  background: var(--surface);
}

.input-group {
  margin-bottom: 20px;
}

.change-display {
  margin-top: 12px;
  padding: 14px 16px;
  background: #e6ffe6;
  border-radius: 16px;
  font-size: 14px;
  font-weight: 700;
  color: var(--success);
}

.change-display p {
  margin: 0;
}

/* Modal Actions */
.modal-actions {
  display: flex;
  gap: 14px;
  margin-top: 24px;
  flex-wrap: wrap;
}

.btn-cancel,
.btn-confirm {
  flex: 1;
  min-width: 130px;
  padding: 14px 16px;
  border: none;
  border-radius: 16px;
  font-size: 15px;
  font-weight: 700;
  cursor: pointer;
  transition: transform 0.25s ease, box-shadow 0.25s ease;
}

.btn-cancel {
  background: var(--surface-soft);
  color: var(--text-primary);
}

.btn-cancel:hover {
  transform: translateY(-2px);
  box-shadow: 0 14px 24px rgba(71, 85, 105, 0.12);
}

.btn-confirm {
  background: linear-gradient(135deg, var(--success) 0%, #059669 100%);
  color: white;
}

.btn-confirm:hover:not(:disabled) {
  transform: translateY(-2px);
  box-shadow: 0 16px 30px rgba(16, 185, 129, 0.18);
}

.btn-confirm:disabled {
  background: #cbd5e1;
  cursor: not-allowed;
}

/* Scrollbar */
.product-grid::-webkit-scrollbar,
.cart-items::-webkit-scrollbar,
.modal-content::-webkit-scrollbar {
  width: 9px;
}

.product-grid::-webkit-scrollbar-track,
.cart-items::-webkit-scrollbar-track,
.modal-content::-webkit-scrollbar-track {
  background: transparent;
}

.product-grid::-webkit-scrollbar-thumb,
.cart-items::-webkit-scrollbar-thumb,
.modal-content::-webkit-scrollbar-thumb {
  background: var(--border);
  border-radius: 5px;
}

.product-grid::-webkit-scrollbar-thumb:hover,
.cart-items::-webkit-scrollbar-thumb:hover,
.modal-content::-webkit-scrollbar-thumb:hover {
  background: #94a3b8;
}

@media (max-width: 1200px) {
  .pos-container {
    flex-direction: column;
    min-height: auto;
  }

  .transaction-sidebar {
    width: 100%;
  }
}

@media (max-width: 860px) {
  .section-header,
  .sidebar-header {
    flex-direction: column;
    align-items: stretch;
  }

  .search-input {
    width: 100%;
    max-width: 100%;
  }
}

@media (max-width: 640px) {
  .product-grid {
    grid-template-columns: 1fr;
  }

  .transaction-summary {
    padding: 18px 18px;
  }
}
</style>
