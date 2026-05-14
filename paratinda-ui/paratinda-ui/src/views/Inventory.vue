<template>
  <div class="app-layout">
    <Sidebar />
    
    <main class="main-content">
      <!-- Top Bar -->
      <header class="top-bar">
        <div class="search-bar">
          <input type="text" v-model="searchQuery" placeholder="Search products...">
        </div>
        
        <div class="top-bar-actions">
          <select v-model="categoryFilter" class="filter-select">
            <option value="">All Categories</option>
            <option value="GROCERY">Grocery</option>
            <option value="GENERAL">General</option>
          </select>

          <select v-model="sortBy" class="sort-select">
            <option value="alphabetical">Sort: Alphabetical (A-Z)</option>
            <option value="category">Sort: By Category</option>
            <option value="expiry">Sort: Nearest Expiration</option>
          </select>

          <button class="btn-primary" @click="showAddModal = true">+ Add Product</button>
        </div>
      </header>

      <!-- Inventory Content -->
      <div class="view-section">
        <section class="inventory-header">
          <h2>Inventory Management</h2>
          <span class="item-count">{{ filteredInventory.length }} Products Found</span>
        </section>

        <div class="product-grid">
          <div v-for="item in filteredInventory" :key="item.id" :class="['prod-card', { 
            'low-stock-border': item.stock <= 5, 
            'out-of-stock': item.stock === 0,
            'near-expiry': isNearExpiry(item)
          }]">
            <div class="prod-image">
              <img v-if="item.image" :src="item.image" alt="Product image" />
              <span v-else class="img-placeholder">📦</span>
              <span class="stock-badge" :class="{ 'bad': item.stock <= 5 }">{{ item.stock }} Left</span>
              <span v-if="isNearExpiry(item)" class="expiry-badge">⏰ Expiring Soon</span>
            </div>
            <div class="prod-details">
              <span class="grab-category">{{ item.category }}</span>
              <h4>{{ item.name }}</h4>
              <p class="price">₱ {{ item.price }}</p>
              <p v-if="item.category === 'GROCERY'" class="expiry-text">Exp: {{ formatDate(item.expiry) }}</p>
              <button class="btn-edit" @click="openEditModal(item)">Edit / View</button>
            </div>
          </div>
          
          <div v-if="filteredInventory.length === 0" class="empty-state">
            <p>📭 No products match your search.</p>
          </div>
        </div>
      </div>
    </main>

    <!-- Add Product Modal -->
    <div v-if="showAddModal" class="modal-overlay" @click.self="showAddModal = false">
      <div class="modal-content">
        <div class="modal-header">
          <h3>Add New Product</h3>
          <button class="btn-close" @click="showAddModal = false">✕</button>
        </div>
        
        <div class="input-group">
          <label>PRODUCT IMAGE</label>
          <div class="upload-zone" @click="$refs.fileInput.click()">
            <input type="file" ref="fileInput" hidden @change="handleUpload">
            <p v-if="!addForm.uploadPreview">Click to upload photo</p>
            <img v-else :src="addForm.uploadPreview" class="preview-img" />
          </div>
        </div>

        <div class="input-group">
          <label>PRODUCT NAME *</label>
          <input
            v-model="addForm.name"
            type="text"
            class="form-input"
            placeholder="e.g. Lucky Me Pancit"
          >
        </div>

        <div class="row-group">
          <div class="input-group">
            <label>PRICE *</label>
            <input
              v-model.number="addForm.price"
              type="number"
              class="form-input"
              placeholder="0.00"
              min="0"
              step="0.01"
            >
          </div>
          <div class="input-group">
            <label>STOCK *</label>
            <input
              v-model.number="addForm.stock"
              type="number"
              class="form-input"
              placeholder="0"
              min="0"
            >
          </div>
        </div>

        <div class="input-group">
          <label>CATEGORY *</label>
          <select v-model="addForm.category" class="form-select">
            <option value="GROCERY">GROCERY</option>
            <option value="GENERAL">GENERAL</option>
          </select>
        </div>

        <div class="input-group">
          <label v-if="addForm.category === 'GROCERY'">EXPIRATION DATE *</label>
          <label v-else>WARRANTY MONTHS *</label>
          <input
            v-model="addForm.detail_value"
            :type="addForm.category === 'GROCERY' ? 'date' : 'number'"
            class="form-input"
            :placeholder="addForm.category === 'GROCERY' ? 'YYYY-MM-DD' : 'e.g. 12'"
          >
        </div>

        <div v-if="feedback.message" :class="['feedback', feedback.type]">
          {{ feedback.message }}
        </div>

        <button class="btn-primary full-width" @click="addProduct" :disabled="isLoading">
          {{ isLoading ? 'Saving...' : 'Add Product' }}
        </button>
      </div>
    </div>

    <!-- Edit/View Product Modal -->
    <div v-if="showEditModal" class="modal-overlay" @click.self="closeEditModal">
      <div class="modal-content">
        <div class="modal-header">
          <h3>{{ isEditMode ? 'Edit Product' : 'View Product' }}</h3>
          <button class="btn-close" @click="closeEditModal">✕</button>
        </div>
        
        <div class="input-group">
          <label>PRODUCT IMAGE</label>
          <div class="upload-zone" @click="$refs.editFileInput.click()">
            <input type="file" ref="editFileInput" hidden @change="handleEditUpload">
            <p v-if="!editForm.uploadPreview">Click to upload photo</p>
            <img v-else :src="editForm.uploadPreview" class="preview-img" />
          </div>
        </div>

        <div class="input-group">
          <label>PRODUCT NAME</label>
          <input
            v-model="editForm.name"
            type="text"
            class="form-input"
            placeholder="Product name"
          >
        </div>

        <div class="row-group">
          <div class="input-group">
            <label>PRICE</label>
            <input
              v-model.number="editForm.price"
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
              v-model.number="editForm.stock"
              type="number"
              class="form-input"
              placeholder="0"
              min="0"
            >
          </div>
        </div>

        <div class="input-group">
          <label>CATEGORY</label>
          <input
            :value="editForm.category"
            type="text"
            class="form-input"
            disabled
          >
        </div>

        <div class="input-group">
          <label v-if="editForm.category === 'GROCERY'">EXPIRATION DATE</label>
          <label v-else>WARRANTY MONTHS</label>
          <input
            v-model="editForm.detail_value"
            :type="editForm.category === 'GROCERY' ? 'date' : 'number'"
            class="form-input"
          >
        </div>

        <div v-if="feedback.message" :class="['feedback', feedback.type]">
          {{ feedback.message }}
        </div>

        <div class="modal-actions">
          <button class="btn-primary" @click="updateProduct" :disabled="isLoading">
            {{ isLoading ? 'Saving...' : 'Save Changes' }}
          </button>
          <button class="btn-danger" @click="deleteProduct" :disabled="isLoading">
            🗑️ Delete
          </button>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, computed, reactive, onMounted } from 'vue'
import { api } from '../api'
import Sidebar from '../components/Sidebar.vue'

export default {
  name: 'Inventory',
  components: {
    Sidebar
  },
  setup() {
    const searchQuery = ref('')
    const categoryFilter = ref('')
    const sortBy = ref('alphabetical')
    const showAddModal = ref(false)
    const showEditModal = ref(false)
    const isLoading = ref(false)
    const isEditMode = ref(false)

    const inventory = ref([
      { id: 1, name: 'Lucky Me Pancit Canton', price: 15, stock: 4, category: 'GROCERY', expiry: '2026-05-15', image: null },
      { id: 2, name: 'Coke 1.5L', price: 65, stock: 12, category: 'GENERAL', expiry: '2027-01-01', image: null },
      { id: 3, name: 'Bear Brand 150g', price: 55, stock: 2, category: 'GROCERY', expiry: '2026-05-20', image: null },
      { id: 4, name: 'Skyflakes 10s', price: 55, stock: 20, category: 'GENERAL', expiry: '2026-12-01', image: null },
      { id: 5, name: 'SafeGuard White', price: 42, stock: 8, category: 'GENERAL', expiry: '2028-01-01', image: null }
    ])

    const addForm = reactive({
      name: '',
      price: null,
      stock: null,
      category: 'GROCERY',
      detail_value: '',
      uploadPreview: null
    })

    const editForm = reactive({
      id: null,
      name: '',
      price: null,
      stock: null,
      category: 'GROCERY',
      detail_value: '',
      uploadPreview: null
    })

    const feedback = reactive({ message: '', type: '' })

    const isNearExpiry = (item) => {
      if (item.category !== 'GROCERY' || !item.expiry) return false
      const thirtyDaysOut = new Date(new Date().getTime() + (30 * 24 * 60 * 60 * 1000))
      return new Date(item.expiry) <= thirtyDaysOut
    }

    const formatDate = (dateStr) => {
      if (!dateStr) return 'N/A'
      const date = new Date(dateStr)
      return date.toLocaleDateString('en-US', { year: 'numeric', month: 'short', day: 'numeric' })
    }

    const filteredInventory = computed(() => {
      let result = [...inventory.value]

      if (searchQuery.value) {
        const q = searchQuery.value.toLowerCase()
        result = result.filter(item => 
          item.name.toLowerCase().includes(q) || 
          item.category.toLowerCase().includes(q)
        )
      }

      if (categoryFilter.value) {
        result = result.filter(item => item.category === categoryFilter.value)
      }

      if (sortBy.value === 'alphabetical') {
        result.sort((a, b) => a.name.localeCompare(b.name))
      } else if (sortBy.value === 'category') {
        result.sort((a, b) => a.category.localeCompare(b.category))
      } else if (sortBy.value === 'expiry') {
        result.sort((a, b) => new Date(a.expiry) - new Date(b.expiry))
      }

      return result
    })

    const setFeedback = (message, type = 'error') => {
      feedback.message = message
      feedback.type = type
      setTimeout(() => {
        feedback.message = ''
        feedback.type = ''
      }, 4000)
    }

    const validateForm = (form) => {
      if (!form.name.trim()) {
        setFeedback('Product name is required.', 'error')
        return false
      }
      if (form.price === null || form.price <= 0) {
        setFeedback('Price must be greater than zero.', 'error')
        return false
      }
      if (form.stock === null || form.stock < 0) {
        setFeedback('Stock quantity must be zero or greater.', 'error')
        return false
      }
      if (!form.detail_value || !form.detail_value.toString().trim()) {
        const fieldName = form.category === 'GROCERY' ? 'Expiration date' : 'Warranty months'
        setFeedback(`${fieldName} is required.`, 'error')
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
          expiry: item.detail_value || '',
          image: item.picture || null
        }))
      } catch (err) {
        console.warn('Could not load backend products:', err)
      }
    }

    const handleUpload = (e) => {
      const file = e.target.files[0]
      if (file) {
        const reader = new FileReader()
        reader.onload = (event) => { addForm.uploadPreview = event.target.result }
        reader.readAsDataURL(file)
      }
    }

    const handleEditUpload = (e) => {
      const file = e.target.files[0]
      if (file) {
        const reader = new FileReader()
        reader.onload = (event) => { editForm.uploadPreview = event.target.result }
        reader.readAsDataURL(file)
      }
    }

    const addProduct = async () => {
      if (!validateForm(addForm)) return

      isLoading.value = true
      try {
        const response = await api.post('/api/products', {
          name: addForm.name,
          price: addForm.price,
          stock: addForm.stock,
          category: addForm.category,
          detail_value: addForm.detail_value,
          picture: addForm.uploadPreview
        })
        setFeedback(response.data.message || 'Product added successfully.', 'success')
        addForm.name = ''
        addForm.price = null
        addForm.stock = null
        addForm.category = 'GROCERY'
        addForm.detail_value = ''
        addForm.uploadPreview = null
        showAddModal.value = false
        await loadProducts()
      } catch (err) {
        const message = err.response?.data?.message || 'Failed to add product.'
        setFeedback(message, 'error')
      } finally {
        isLoading.value = false
      }
    }

    const openEditModal = (item) => {
      isEditMode.value = true
      editForm.id = item.id
      editForm.name = item.name
      editForm.price = item.price
      editForm.stock = item.stock
      editForm.category = item.category
      editForm.detail_value = item.expiry
      editForm.uploadPreview = item.image
      showEditModal.value = true
    }

    const closeEditModal = () => {
      showEditModal.value = false
      editForm.id = null
      editForm.name = ''
      editForm.price = null
      editForm.stock = null
      editForm.category = 'GROCERY'
      editForm.detail_value = ''
      editForm.uploadPreview = null
    }

    const updateProduct = async () => {
      if (!validateForm(editForm)) return

      isLoading.value = true
      try {
        const response = await api.put(`/api/products/${editForm.id}`, {
          name: editForm.name,
          price: editForm.price,
          stock: editForm.stock,
          category: editForm.category,
          detail_value: editForm.detail_value,
          picture: editForm.uploadPreview
        })
        setFeedback(response.data.message || 'Product updated successfully.', 'success')
        closeEditModal()
        await loadProducts()
      } catch (err) {
        const message = err.response?.data?.message || 'Failed to update product.'
        setFeedback(message, 'error')
      } finally {
        isLoading.value = false
      }
    }

    const deleteProduct = async () => {
      if (!confirm('Are you sure you want to delete this product?')) return

      isLoading.value = true
      try {
        const response = await api.delete(`/api/products/${editForm.id}`)
        setFeedback(response.data.message || 'Product deleted successfully.', 'success')
        closeEditModal()
        await loadProducts()
      } catch (err) {
        const message = err.response?.data?.message || 'Failed to delete product.'
        setFeedback(message, 'error')
      } finally {
        isLoading.value = false
      }
    }

    onMounted(() => {
      loadProducts()
    })

    return {
      searchQuery,
      categoryFilter,
      sortBy,
      showAddModal,
      showEditModal,
      isLoading,
      isEditMode,
      inventory,
      addForm,
      editForm,
      feedback,
      filteredInventory,
      isNearExpiry,
      formatDate,
      handleUpload,
      handleEditUpload,
      addProduct,
      openEditModal,
      closeEditModal,
      updateProduct,
      deleteProduct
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
  display: flex;
  flex-direction: column;
  overflow: hidden;
  min-height: 100vh;
}

/* Top Bar */
.top-bar {
  background: var(--surface);
  padding: 20px 28px;
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 16px;
  border-bottom: 1px solid var(--border);
  box-shadow: 0 15px 30px rgba(15, 118, 110, 0.08);
}

.search-bar {
  flex: 1;
  min-width: 220px;
}

.search-bar input {
  width: 100%;
  max-width: 520px;
  padding: 14px 16px;
  border: 1px solid var(--border);
  border-radius: 14px;
  font-size: 14px;
  background: var(--surface-soft);
  color: var(--text-primary);
  transition: border-color 0.25s ease, box-shadow 0.25s ease;
}

.search-bar input:focus {
  outline: none;
  border-color: var(--primary);
  box-shadow: 0 0 0 4px rgba(20, 184, 166, 0.12);
  background: var(--surface);
}

.top-bar-actions {
  display: flex;
  flex-wrap: wrap;
  gap: 12px;
  align-items: center;
}

.filter-select,
.sort-select {
  min-width: 120px;
  padding: 12px 14px;
  border: 1px solid var(--border);
  border-radius: 14px;
  font-size: 14px;
  background: var(--surface);
  color: var(--text-primary);
  cursor: pointer;
}

.btn-primary {
  padding: 12px 24px;
  background: linear-gradient(135deg, var(--primary) 0%, var(--primary-light) 100%);
  border: none;
  border-radius: 14px;
  color: white;
  font-weight: 700;
  cursor: pointer;
  transition: transform 0.25s ease, box-shadow 0.25s ease;
  font-size: 14px;
}

.btn-primary:hover {
  transform: translateY(-2px);
  box-shadow: 0 16px 30px rgba(15, 118, 110, 0.16);
}

/* Main View */
.view-section {
  flex: 1;
  overflow-y: auto;
  padding: 28px;
  box-sizing: border-box;
}

.inventory-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 16px;
  margin-bottom: 28px;
}

.inventory-header h2 {
  margin: 0;
  font-size: 26px;
  color: var(--text-primary);
}

.item-count {
  font-size: 14px;
  color: var(--text-secondary);
}

/* Product Grid */
.product-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(240px, 1fr));
  gap: 22px;
}

.prod-card {
  background: var(--surface);
  border-radius: 20px;
  overflow: hidden;
  box-shadow: var(--shadow);
  transition: transform 0.3s ease, box-shadow 0.3s ease;
  position: relative;
  border: 1px solid transparent;
}

.prod-card:hover {
  transform: translateY(-4px);
  box-shadow: 0 22px 50px rgba(15, 118, 110, 0.12);
}

.prod-card.low-stock-border {
  border-color: #f59e0b;
}

.prod-card.out-of-stock {
  opacity: 0.8;
  border-color: #ef4444;
}

.prod-card.near-expiry {
  border-left: 4px solid #ef4444;
}

.prod-image {
  width: 100%;
  height: 200px;
  background: var(--surface-soft);
  display: flex;
  align-items: center;
  justify-content: center;
  overflow: hidden;
}

.prod-image img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.img-placeholder {
  font-size: 48px;
}

.stock-badge,
.expiry-badge {
  position: absolute;
  top: 12px;
  padding: 6px 10px;
  border-radius: 10px;
  font-size: 12px;
  font-weight: 700;
  color: white;
}

.stock-badge {
  right: 12px;
  background: var(--success);
}

.stock-badge.bad,
.expiry-badge {
  background: var(--danger);
}

.expiry-badge {
  left: 12px;
}

.prod-details {
  padding: 18px 18px 20px;
}

.grab-category {
  display: inline-block;
  margin-bottom: 10px;
  font-size: 11px;
  color: var(--text-secondary);
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.08em;
}

.prod-details h4 {
  margin: 0 0 10px 0;
  font-size: 18px;
  color: var(--text-primary);
  line-height: 1.3;
  max-height: 3.6em;
  overflow: hidden;
}

.price {
  margin: 0 0 10px 0;
  font-size: 16px;
  font-weight: 700;
  color: var(--primary);
}

.expiry-text {
  margin: 0 0 16px 0;
  font-size: 13px;
  color: var(--text-secondary);
}

.btn-edit {
  width: 100%;
  padding: 12px 14px;
  background: linear-gradient(135deg, var(--primary) 0%, var(--primary-light) 100%);
  border: none;
  border-radius: 14px;
  color: white;
  font-size: 14px;
  font-weight: 700;
  cursor: pointer;
  transition: transform 0.25s ease, box-shadow 0.25s ease;
}

.btn-edit:hover {
  transform: translateY(-2px);
  box-shadow: 0 14px 32px rgba(15, 118, 110, 0.18);
}

.empty-state {
  grid-column: 1 / -1;
  text-align: center;
  padding: 60px 20px;
  color: var(--text-secondary);
  font-size: 16px;
}

/* Modal */
.modal-overlay {
  position: fixed;
  inset: 0;
  background: rgba(15, 23, 42, 0.55);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 2000;
}

.modal-content {
  background: var(--surface);
  border-radius: 20px;
  padding: 32px;
  max-width: 520px;
  width: min(92%, 520px);
  max-height: 90vh;
  overflow-y: auto;
  box-shadow: 0 22px 65px rgba(15, 118, 110, 0.16);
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

.input-group {
  margin-bottom: 18px;
}

.input-group label {
  display: block;
  font-size: 12px;
  font-weight: 700;
  color: var(--text-primary);
  margin-bottom: 8px;
  text-transform: uppercase;
  letter-spacing: 0.08em;
}

.form-input,
.form-select {
  width: 100%;
  padding: 14px 16px;
  border: 1px solid var(--border);
  border-radius: 14px;
  font-size: 14px;
  box-sizing: border-box;
  background: var(--surface-soft);
  color: var(--text-primary);
}

.form-input:focus,
.form-select:focus {
  outline: none;
  border-color: var(--primary);
  box-shadow: 0 0 0 4px rgba(20, 184, 166, 0.12);
  background: var(--surface);
}

.form-input:disabled {
  background: #f2f7f6;
  cursor: not-allowed;
}

.upload-zone {
  border: 2px dashed var(--border);
  border-radius: 16px;
  padding: 30px;
  text-align: center;
  cursor: pointer;
  transition: all 0.25s ease;
  background: var(--surface-soft);
}

.upload-zone:hover {
  border-color: var(--primary);
  background: #eef9f8;
}

.upload-zone p {
  margin: 0;
  color: var(--text-secondary);
  font-size: 14px;
}

.preview-img {
  max-width: 100%;
  max-height: 220px;
  border-radius: 14px;
}

.row-group {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 18px;
}

.feedback {
  padding: 14px 16px;
  border-radius: 14px;
  margin-bottom: 18px;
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

.modal-actions {
  display: flex;
  gap: 12px;
  margin-top: 24px;
  flex-wrap: wrap;
}

.btn-danger {
  flex: 1;
  padding: 14px 18px;
  background: var(--danger);
  border: none;
  border-radius: 14px;
  color: white;
  font-weight: 700;
  cursor: pointer;
  transition: transform 0.25s ease, box-shadow 0.25s ease;
  font-size: 14px;
}

.btn-danger:hover {
  transform: translateY(-2px);
  box-shadow: 0 14px 28px rgba(239, 68, 68, 0.22);
}

.btn-primary {
  flex: 1;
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
  background: #aac0bf;
}

.modal-content::-webkit-scrollbar {
  width: 8px;
}

.modal-content::-webkit-scrollbar-track {
  background: transparent;
}

.modal-content::-webkit-scrollbar-thumb {
  background: var(--border);
  border-radius: 4px;
}

@media (max-width: 1024px) {
  .main-content {
    margin-left: 0;
  }

  .top-bar {
    flex-direction: column;
    align-items: stretch;
    padding: 18px 22px;
  }

  .search-bar input {
    max-width: 100%;
  }

  .view-section {
    padding: 22px;
  }
}

@media (max-width: 768px) {
  .inventory-header {
    flex-direction: column;
    align-items: flex-start;
  }

  .product-grid {
    grid-template-columns: repeat(auto-fill, minmax(220px, 1fr));
  }

  .row-group {
    grid-template-columns: 1fr;
  }
}

@media (max-width: 560px) {
  .app-layout {
    flex-direction: column;
  }

  .product-grid {
    grid-template-columns: 1fr;
  }

  .btn-primary {
    width: 100%;
  }
}
</style>
