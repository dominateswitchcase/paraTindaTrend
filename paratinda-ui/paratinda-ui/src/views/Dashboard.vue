<template>
  <div class="app-layout">
    <Sidebar />
    
    <main class="main-content">
      <!-- Top Bar -->
      <header class="top-bar">
        <div class="search-bar">
          <input type="text" v-model="searchQuery" placeholder="Search products or categories...">
        </div>
        
        <div class="top-bar-actions">
          <button class="btn-primary" @click="showAddModal = true">+ Add Product</button>
          
          <div class="cash-drawer">
            <span class="wallet-icon">💰</span>
            <div class="cash-text">
              <label>CASH DRAWER</label>
              <span>₱ {{ cashDrawer.toLocaleString(undefined, {minimumFractionDigits: 2}) }}</span>
            </div>
          </div>
        </div>
      </header>

      <!-- Dashboard Content -->
      <div class="view-section">
        <!-- Status Alerts -->
        <section class="alerts-container">
          <div v-if="lowStockItems.length > 0" class="alert-card danger">
            <div class="alert-icon">⚠️</div>
            <div class="alert-info">
              <h4>{{ lowStockItems.length }} Running Low</h4>
              <p>Critical stock levels detected in your inventory.</p>
            </div>
          </div>
          <div v-if="nearExpiryItems.length > 0" class="alert-card warning">
            <div class="alert-icon">📅</div>
            <div class="alert-info">
              <h4>{{ nearExpiryItems.length }} Near Expiration</h4>
              <p>Items expiring within 30 days. Recommend flash sale.</p>
            </div>
          </div>
        </section>

        <!-- Analytics Cards -->
        <section class="analytics-section">
          <div class="metric-card">
            <div class="metric-icon">📊</div>
            <div class="metric-content">
              <p class="metric-label">Total Stock</p>
              <p class="metric-value">{{ totalStock }}</p>
            </div>
          </div>

          <div class="metric-card">
            <div class="metric-icon">💵</div>
            <div class="metric-content">
              <p class="metric-label">Total Revenue</p>
              <p class="metric-value">₱{{ totalRevenue.toLocaleString(undefined, {minimumFractionDigits: 2}) }}</p>
            </div>
          </div>

          <div class="metric-card">
            <div class="metric-icon">📦</div>
            <div class="metric-content">
              <p class="metric-label">Inventory Value</p>
              <p class="metric-value">₱{{ inventoryValue.toLocaleString(undefined, {minimumFractionDigits: 2}) }}</p>
            </div>
          </div>

          <div class="metric-card">
            <div class="metric-icon">🧾</div>
            <div class="metric-content">
              <p class="metric-label">Expected Tax</p>
              <p class="metric-value">₱{{ expectedTax.toLocaleString(undefined, {minimumFractionDigits: 2}) }}</p>
            </div>
          </div>
        </section>

        <!-- Stock Distribution Chart -->
        <section class="chart-section">
          <h3>Stock Distribution</h3>
          <div class="chart-container">
            <div class="chart-bar">
              <div class="bar-label">Grocery</div>
              <div class="bar-wrapper">
                <div class="bar-fill" :style="{ width: groceryPercentage + '%' }"></div>
              </div>
              <div class="bar-value">{{ groceryStock }}</div>
            </div>
            <div class="chart-bar">
              <div class="bar-label">General</div>
              <div class="bar-wrapper">
                <div class="bar-fill" :style="{ width: generalPercentage + '%' }"></div>
              </div>
              <div class="bar-value">{{ generalStock }}</div>
            </div>
          </div>
        </section>
      </div>
    </main>

    <!-- Add Product Modal -->
    <div v-if="showAddModal" class="modal-overlay" @click.self="showAddModal = false">
      <div class="modal-content">
        <div class="modal-header">
          <h3>Add New Item</h3>
          <button class="btn-close" @click="showAddModal = false">✕</button>
        </div>
        
        <div class="input-group">
          <label>PRODUCT IMAGE</label>
          <div class="upload-zone" @click="$refs.fileInput.click()">
            <input type="file" ref="fileInput" hidden @change="handleMockUpload">
            <p v-if="!uploadPreview">Click to upload photo</p>
            <img v-else :src="uploadPreview" class="preview-img" />
          </div>
        </div>

        <div class="input-group">
          <label>PRODUCT NAME</label>
          <input
            v-model="addProductForm.name"
            type="text"
            class="form-input"
            placeholder="e.g. Magic Sarap"
          >
        </div>

        <div class="row-group">
          <div class="input-group">
            <label>PRICE</label>
            <input
              v-model.number="addProductForm.price"
              type="number"
              class="form-input"
              placeholder="0.00"
              min="0"
              step="0.01"
            >
          </div>
          <div class="input-group">
            <label>STOCK</label>
            <input
              v-model.number="addProductForm.stock"
              type="number"
              class="form-input"
              placeholder="0"
              min="0"
            >
          </div>
        </div>

        <div class="input-group">
          <label>CATEGORY</label>
          <select v-model="addProductForm.category" class="form-select">
            <option value="GROCERY">GROCERY</option>
            <option value="GENERAL">GENERAL</option>
          </select>
        </div>

        <div class="input-group">
          <label v-if="addProductForm.category === 'GROCERY'">EXPIRATION DATE</label>
          <label v-else>WARRANTY MONTHS</label>
          <input
            v-model="addProductForm.detail_value"
            :type="addProductForm.category === 'GROCERY' ? 'date' : 'number'"
            class="form-input"
            :placeholder="addProductForm.category === 'GROCERY' ? 'YYYY-MM-DD' : 'e.g. 12'"
          >
        </div>

        <div v-if="addProductFeedback.message" :class="['feedback', addProductFeedback.type]">
          {{ addProductFeedback.message }}
        </div>

        <button class="btn-primary full-width" @click="registerProduct" :disabled="addProductLoading">
          {{ addProductLoading ? 'Saving...' : 'Register Product' }}
        </button>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, computed, reactive, onMounted } from 'vue'
import { api } from '../api'
import Sidebar from '../components/Sidebar.vue' 

export default {
  name: 'Dashboard',
  components: {
    Sidebar
  },
  setup() {
    const showAddModal = ref(false)
    const uploadPreview = ref(null)
    const searchQuery = ref('')
    const cashDrawer = ref(2450.75)
    
    const addProductForm = reactive({
      name: '',
      price: null,
      stock: null,
      category: 'GROCERY',
      detail_value: ''
    })

    const addProductFeedback = reactive({ message: '', type: '' })
    const addProductLoading = ref(false)

    const inventory = ref([
      { id: 1, name: 'Lucky Me Pancit Canton', price: 15, stock: 4, category: 'GROCERY', expiry: '2026-05-15', image: null },
      { id: 2, name: 'Coke 1.5L', price: 65, stock: 12, category: 'GENERAL', expiry: '2027-01-01', image: null },
      { id: 3, name: 'Bear Brand 150g', price: 55, stock: 2, category: 'GROCERY', expiry: '2026-05-20', image: null },
      { id: 4, name: 'Skyflakes 10s', price: 55, stock: 20, category: 'GENERAL', expiry: '2026-12-01', image: null },
      { id: 5, name: 'SafeGuard White', price: 42, stock: 8, category: 'GENERAL', expiry: '2028-01-01', image: null }
    ])

    const transactions = ref([
      { id: 101, amount: 65 },
      { id: 102, amount: 15 }
    ])

    const totalStock = computed(() => {
      return inventory.value.reduce((sum, item) => sum + item.stock, 0)
    })

    const totalRevenue = computed(() => {
      return transactions.value.reduce((sum, tx) => sum + tx.amount, 0)
    })

    const inventoryValue = computed(() => {
      return inventory.value.reduce((sum, item) => sum + (item.price * item.stock), 0)
    })

    const expectedTax = computed(() => {
      return inventoryValue.value * 0.12 // 12% VAT
    })

    const groceryStock = computed(() => {
      return inventory.value
        .filter(item => item.category === 'GROCERY')
        .reduce((sum, item) => sum + item.stock, 0)
    })

    const generalStock = computed(() => {
      return inventory.value
        .filter(item => item.category === 'GENERAL')
        .reduce((sum, item) => sum + item.stock, 0)
    })

    const groceryPercentage = computed(() => {
      const total = groceryStock.value + generalStock.value
      return total > 0 ? Math.round((groceryStock.value / total) * 100) : 0
    })

    const generalPercentage = computed(() => {
      return 100 - groceryPercentage.value
    })

    const lowStockItems = computed(() => inventory.value.filter(i => i.stock <= 5 && i.stock > 0))

    const nearExpiryItems = computed(() => {
      const thirtyDaysOut = new Date(new Date().getTime() + (30 * 24 * 60 * 60 * 1000))
      return inventory.value.filter(i => new Date(i.expiry) <= thirtyDaysOut)
    })

    const setAddProductFeedback = (message, type = 'error') => {
      addProductFeedback.message = message
      addProductFeedback.type = type
    }

    const validateAddProductForm = () => {
      if (!addProductForm.name.trim()) {
        setAddProductFeedback('Product name is required.', 'error')
        return false
      }
      if (addProductForm.price === null || addProductForm.price <= 0) {
        setAddProductFeedback('Price must be greater than zero.', 'error')
        return false
      }
      if (addProductForm.stock === null || addProductForm.stock < 0) {
        setAddProductFeedback('Stock quantity must be zero or greater.', 'error')
        return false
      }
      if (!addProductForm.detail_value || !addProductForm.detail_value.toString().trim()) {
        const fieldName = addProductForm.category === 'GROCERY' ? 'Expiration date' : 'Warranty months'
        setAddProductFeedback(`${fieldName} is required.`, 'error')
        return false
      }
      return true
    }

    const loadProducts = async () => {
      try {
        const response = await api.get('/api/products')
        inventory.value = response.data.products.map((item) => ({
          id: item.prod_id,
          name: item.name,
          price: item.price,
          stock: item.stock_qty,
          category: item.category,
          expiry: item.category === 'GROCERY' ? item.detail_value : '',
          image: null
        }))
      } catch (err) {
        console.warn('Could not load backend products:', err)
      }
    }

    const registerProduct = async () => {
      if (!validateAddProductForm()) {
        return
      }

      addProductLoading.value = true
      setAddProductFeedback('', '')

      try {
        const response = await api.post('/api/products', {
          name: addProductForm.name,
          price: addProductForm.price,
          stock: addProductForm.stock,
          category: addProductForm.category,
          detail_value: addProductForm.detail_value
        })
        setAddProductFeedback(response.data.message || 'Product saved successfully.', 'success')
        await loadProducts()
        addProductForm.name = ''
        addProductForm.price = null
        addProductForm.stock = null
        addProductForm.category = 'GROCERY'
        addProductForm.detail_value = ''
        uploadPreview.value = null
        showAddModal.value = false
      } catch (err) {
        const message = err.response?.data?.message || 'Failed to submit product.'
        setAddProductFeedback(message, 'error')
      } finally {
        addProductLoading.value = false
      }
    }

    const handleMockUpload = (e) => {
      const file = e.target.files[0]
      if (file) {
        const reader = new FileReader()
        reader.onload = (event) => { uploadPreview.value = event.target.result }
        reader.readAsDataURL(file)
      }
    }

    onMounted(() => {
      loadProducts()
    })

    return {
      showAddModal,
      uploadPreview,
      searchQuery,
      cashDrawer,
      addProductForm,
      addProductFeedback,
      addProductLoading,
      inventory,
      totalStock,
      totalRevenue,
      inventoryValue,
      expectedTax,
      groceryStock,
      generalStock,
      groceryPercentage,
      generalPercentage,
      lowStockItems,
      nearExpiryItems,
      registerProduct,
      handleMockUpload,
      setAddProductFeedback
    }
  }
}
</script>

<style scoped>
/* ==========================================
   COLOR & DESIGN SYSTEM
   ========================================== */
:root {
  --primary: #0f766e;
  --primary-light: #14b8a6;
  --secondary: #06b6d4;
  --accent: #3b82f6;
  --danger: #ef4444;
  --success: #10b981;
  --warning: #f59e0b;
  --bg-light: #f8fafc;
  --bg-dark: #1e293b;
  --surface: #ffffff;
  --text-primary: #1e293b;
  --text-secondary: #64748b;
  --border: #e2e8f0;
}

/* ==========================================
   LAYOUT STYLES
   ========================================== */
.app-layout {
  display: flex;
  min-height: 100vh;
  width: 100%;
  background: #ffffff;
}
.main-content {
  margin-left: 260px;
  flex: 1;
  min-width: 0;
  display: flex;
  flex-direction: column;
  overflow: auto;
  min-height: 100vh;
}
/* Top Bar */
.top-bar {
  background: white;
  padding: 16px 28px;
  display: flex;
  justify-content: space-between;
  align-items: center;
  border-bottom: 1px solid var(--border);
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.08);
}

.search-bar {
  flex-grow: 1;
  margin-right: 24px;
}

.search-bar input {
  width: 100%;
  max-width: 420px;
  padding: 11px 15px;
  border: 1px solid var(--border);
  border-radius: 8px;
  font-size: 14px;
  transition: all 0.3s ease;
  background: var(--bg-light);
  color: var(--text-primary);
}

.search-bar input::placeholder {
  color: var(--text-secondary);
}

.search-bar input:focus {
  outline: none;
  border-color: var(--primary);
  background: white;
  box-shadow: 0 0 0 3px rgba(15, 118, 110, 0.1);
}

.top-bar-actions {
  display: flex;
  align-items: center;
  gap: 18px;
}

.btn-primary {
  padding: 11px 20px;
  background: linear-gradient(135deg, var(--primary) 0%, var(--primary-light) 100%);
  border: none;
  border-radius: 8px;
  color: white;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;
  font-size: 14px;
  box-shadow: 0 2px 8px rgba(15, 118, 110, 0.2);
}

.btn-primary:hover {
  transform: translateY(-2px);
  box-shadow: 0 4px 16px rgba(15, 118, 110, 0.3);
}

.cash-drawer {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 11px 16px;
  background: linear-gradient(135deg, var(--success) 0%, #059669 100%);
  border-radius: 8px;
  border: 1px solid rgba(16, 185, 129, 0.2);
  box-shadow: 0 2px 8px rgba(16, 185, 129, 0.15);
}

.wallet-icon {
  font-size: 20px;
}

.cash-text {
  text-align: right;
}

.cash-text label {
  display: block;
  font-size: 10px;
  color: rgba(255, 255, 255, 0.85);
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.5px;
  margin-bottom: 2px;
}

.cash-text span {
  display: block;
  font-size: 16px;
  font-weight: 700;
  color: white;
}

/* Main View Section */
.view-section {
  flex: 1;
  overflow-y: auto;
  overflow-x: hidden;
  padding: 28px;
  box-sizing: border-box;
  width: 100%;
}

/* Alerts */
.alerts-container {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
  gap: 16px;
  margin-bottom: 28px;
}

.alert-card {
  display: flex;
  gap: 14px;
  padding: 16px;
  border-radius: 10px;
  border-left: 4px solid;
  background: white;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.05);
  transition: all 0.3s ease;
}

.alert-card:hover {
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
}

.alert-card.danger {
  background: #fef2f2;
  border-left-color: var(--danger);
}

.alert-card.warning {
  background: #fffbeb;
  border-left-color: var(--warning);
}

.alert-icon {
  font-size: 24px;
}

.alert-info h4 {
  margin: 0 0 4px 0;
  font-size: 14px;
  color: var(--text-primary);
  font-weight: 600;
}

.alert-info p {
  margin: 0;
  font-size: 13px;
  color: var(--text-secondary);
}

/* Analytics Section */
.analytics-section {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
  gap: 18px;
  margin-bottom: 28px;
}

.metric-card {
  background: white;
  padding: 20px;
  border-radius: 10px;
  display: flex;
  gap: 14px;
  align-items: flex-start;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.05);
  transition: all 0.3s ease;
  border: 1px solid var(--border);
}

.metric-card:hover {
  transform: translateY(-4px);
  box-shadow: 0 8px 20px rgba(0, 0, 0, 0.1);
  border-color: var(--primary);
}

.metric-icon {
  font-size: 32px;
  line-height: 1;
}

.metric-content {
  flex-grow: 1;
}

.metric-label {
  margin: 0;
  font-size: 12px;
  color: var(--text-secondary);
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.5px;
}

.metric-value {
  margin: 8px 0 0 0;
  font-size: 26px;
  font-weight: 700;
  color: var(--text-primary);
}

/* Chart Section */
.chart-section {
  background: white;
  padding: 24px;
  border-radius: 10px;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.05);
  border: 1px solid var(--border);
}

.chart-section h3 {
  margin: 0 0 24px 0;
  font-size: 16px;
  font-weight: 700;
  color: var(--text-primary);
}

.chart-container {
  display: flex;
  flex-direction: column;
  gap: 28px;
}

.chart-bar {
  display: flex;
  align-items: center;
  gap: 16px;
}

.bar-label {
  width: 100px;
  font-weight: 600;
  color: var(--text-primary);
  font-size: 14px;
}

.bar-wrapper {
  flex-grow: 1;
  height: 36px;
  background: var(--bg-light);
  border-radius: 18px;
  overflow: hidden;
}

.bar-fill {
  height: 100%;
  background: linear-gradient(90deg, var(--primary) 0%, var(--primary-light) 100%);
  border-radius: 18px;
  transition: width 0.4s cubic-bezier(0.4, 0, 0.2, 1);
  box-shadow: 0 2px 8px rgba(15, 118, 110, 0.2);
}

.bar-value {
  width: 60px;
  text-align: right;
  font-weight: 700;
  color: var(--text-primary);
  font-size: 15px;
}

/* Modal */
.modal-overlay {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: rgba(30, 41, 59, 0.6);
  backdrop-filter: blur(4px);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 2000;
}

.modal-content {
  background: white;
  border-radius: 12px;
  padding: 32px;
  max-width: 520px;
  width: 90%;
  max-height: 90vh;
  overflow-y: auto;
  box-shadow: 0 20px 60px rgba(0, 0, 0, 0.15);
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
  font-size: 20px;
  color: var(--text-primary);
  font-weight: 700;
}

.btn-close {
  background: none;
  border: none;
  font-size: 24px;
  cursor: pointer;
  color: var(--text-secondary);
  transition: all 0.3s ease;
  width: 32px;
  height: 32px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.btn-close:hover {
  color: var(--text-primary);
  background: var(--bg-light);
  border-radius: 6px;
}

.input-group {
  margin-bottom: 16px;
}

.input-group label {
  display: block;
  font-size: 12px;
  font-weight: 700;
  color: var(--text-primary);
  margin-bottom: 8px;
  text-transform: uppercase;
  letter-spacing: 0.5px;
}

.form-input,
.form-select {
  width: 100%;
  padding: 11px 12px;
  border: 1px solid var(--border);
  border-radius: 8px;
  font-size: 14px;
  box-sizing: border-box;
  transition: all 0.3s ease;
  background: white;
  color: var(--text-primary);
}

.form-input:focus,
.form-select:focus {
  outline: none;
  border-color: var(--primary);
  box-shadow: 0 0 0 3px rgba(15, 118, 110, 0.1);
  background: white;
}

.upload-zone {
  border: 2px dashed var(--border);
  border-radius: 10px;
  padding: 32px;
  text-align: center;
  cursor: pointer;
  transition: all 0.3s ease;
  background: var(--bg-light);
}

.upload-zone:hover {
  border-color: var(--primary);
  background: rgba(15, 118, 110, 0.05);
}

.upload-zone p {
  margin: 0;
  color: var(--text-secondary);
  font-size: 14px;
}

.preview-img {
  max-width: 100%;
  max-height: 200px;
  border-radius: 8px;
  margin-top: 12px;
}

.row-group {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 16px;
}

.feedback {
  padding: 12px 16px;
  border-radius: 8px;
  margin-bottom: 16px;
  font-size: 13px;
  border-left: 4px solid;
}

.feedback.error {
  background: #fef2f2;
  color: #991b1b;
  border-left-color: var(--danger);
}

.feedback.success {
  background: #f0fdf4;
  color: #166534;
  border-left-color: var(--success);
}

.full-width {
  width: 100%;
}

/* Scrollbar */
.view-section::-webkit-scrollbar {
  width: 8px;
}

.view-section::-webkit-scrollbar-track {
  background: transparent;
}

.view-section::-webkit-scrollbar-thumb {
  background: var(--border);
  border-radius: 4px;
}

.view-section::-webkit-scrollbar-thumb:hover {
  background: #cbd5e1;
}

/* Responsive Design */
@media (max-width: 1024px) {
  /* .main-content {
    margin-left: 240px;
  } */

  .top-bar {
    padding: 14px 20px;
  }

  .search-bar {
    margin-right: 16px;
  }

  .search-bar input {
    max-width: 300px;
  }

  .top-bar-actions {
    gap: 12px;
  }

  .view-section {
    padding: 20px;
  }

  .analytics-section {
    grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
    gap: 16px;
  }

  .metric-card {
    padding: 16px;
    gap: 12px;
  }

  .metric-icon {
    font-size: 28px;
  }

  .metric-value {
    font-size: 22px;
  }

  .chart-section {
    padding: 20px;
  }

  .modal-content {
    padding: 24px;
  }

  .row-group {
    gap: 12px;
  }
}

@media (max-width: 768px) {
  .main-content {
    margin-left: 220px;
  }

  .top-bar {
    padding: 12px 16px;
    flex-direction: column;
    gap: 12px;
    align-items: stretch;
  }

  .search-bar {
    margin-right: 0;
  }

  .search-bar input {
    width: 100%;
    max-width: 100%;
  }

  .top-bar-actions {
    width: 100%;
    justify-content: space-between;
  }

  .btn-primary,
  .cash-drawer {
    white-space: nowrap;
  }

  .view-section {
    padding: 16px;
  }

  .alerts-container {
    grid-template-columns: 1fr;
    gap: 12px;
    margin-bottom: 20px;
  }

  .analytics-section {
    grid-template-columns: repeat(2, 1fr);
    gap: 12px;
    margin-bottom: 20px;
  }

  .metric-card {
    padding: 14px;
    gap: 10px;
  }

  .metric-icon {
    font-size: 24px;
  }

  .metric-value {
    font-size: 20px;
  }

  .metric-label {
    font-size: 11px;
  }

  .chart-section {
    padding: 16px;
  }

  .chart-container {
    gap: 20px;
  }

  .chart-bar {
    gap: 12px;
  }

  .bar-label {
    width: 80px;
    font-size: 13px;
  }

  .bar-value {
    width: 50px;
    font-size: 14px;
  }

  .modal-content {
    max-width: 90%;
    padding: 20px;
  }

  .modal-header h3 {
    font-size: 18px;
  }

  .row-group {
    grid-template-columns: 1fr;
    gap: 12px;
  }

  .upload-zone {
    padding: 24px 16px;
  }

  .form-input,
  .form-select {
    padding: 10px 11px;
    font-size: 13px;
  }

  .btn-primary {
    padding: 10px 16px;
    font-size: 13px;
  }
}

@media (max-width: 480px) {
  .main-content {
    margin-left: 70px;
  }

  .top-bar {
    padding: 10px 12px;
  }

  .search-bar input {
    font-size: 13px;
    padding: 10px 12px;
  }

  .top-bar-actions {
    flex-direction: column;
    gap: 10px;
  }

  .btn-primary,
  .cash-drawer {
    width: 100%;
  }

  .cash-drawer {
    justify-content: center;
    padding: 10px 12px;
  }

  .cash-text label {
    font-size: 9px;
  }

  .cash-text span {
    font-size: 14px;
  }

  .view-section {
    padding: 12px;
  }

  .alerts-container {
    margin-bottom: 16px;
  }

  .alert-card {
    padding: 12px;
    gap: 10px;
  }

  .alert-icon {
    font-size: 20px;
  }

  .alert-info h4 {
    font-size: 13px;
  }

  .alert-info p {
    font-size: 12px;
  }

  .analytics-section {
    grid-template-columns: 1fr;
    margin-bottom: 16px;
  }

  .metric-card {
    padding: 12px;
  }

  .metric-icon {
    font-size: 22px;
  }

  .metric-value {
    font-size: 18px;
  }

  .metric-label {
    font-size: 10px;
  }

  .chart-section {
    padding: 12px;
  }

  .chart-section h3 {
    font-size: 14px;
    margin-bottom: 16px;
  }

  .chart-bar {
    gap: 10px;
  }

  .bar-label {
    width: 60px;
    font-size: 12px;
  }

  .bar-wrapper {
    height: 28px;
  }

  .bar-value {
    width: 40px;
    font-size: 12px;
  }

  .modal-overlay {
    padding: 16px;
  }

  .modal-content {
    width: 100%;
    padding: 16px;
    border-radius: 10px;
  }

  .modal-header {
    margin-bottom: 16px;
    padding-bottom: 12px;
  }

  .modal-header h3 {
    font-size: 16px;
  }

  .input-group {
    margin-bottom: 12px;
  }

  .input-group label {
    font-size: 11px;
  }

  .form-input,
  .form-select {
    padding: 9px 10px;
    font-size: 12px;
  }

  .upload-zone {
    padding: 20px 12px;
  }

  .row-group {
    grid-template-columns: 1fr;
  }

  .btn-primary {
    padding: 9px 12px;
    font-size: 12px;
  }

  .feedback {
    font-size: 12px;
    padding: 10px 12px;
  }
}
</style>
