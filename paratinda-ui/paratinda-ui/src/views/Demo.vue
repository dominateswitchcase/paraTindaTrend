<template>
  <div class="dashboard-wrapper">
    <!-- ========================================== -->
    <!-- 1. SIDEBAR NAVIGATION                      -->
    <!-- ========================================== -->
    <aside class="sidebar">
      <div class="logo-section">
        <div class="logo-container">
           <span>📦</span>
        </div>
        <div class="brand-info">
          <h1 class="brand-name">ParaTinda</h1>
          <p class="brand-tagline">MANAGEMENT SYSTEM</p>
        </div>
      </div>
      
      <nav class="nav-links">
        <div 
          v-for="tab in tabs" 
          :key="tab"
          @click="activeTab = tab"
          :class="['nav-item', { active: activeTab === tab }]">
          {{ getTabIcon(tab) }} {{ tab }}
        </div>
      </nav>

      <!-- Clickable User Profile -->
      <div class="user-profile" @click="openProfileEdit" title="Click to edit profile">
        <div class="avatar">{{ computedInitials }}</div>
        <div class="user-text">
          <p class="user-name">{{ userName }} <span class="edit-icon">✎</span></p>
          <p class="user-role">{{ userRole }}</p>
        </div>
      </div>

      <button class="btn-logout sidebar-logout" @click="logout">Logout</button>
    </aside>

    <!-- ========================================== -->
    <!-- 2. MAIN CONTENT AREA                       -->
    <!-- ========================================== -->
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

      <!-- ---------------------------------------- -->
      <!-- VIEW 1: MAIN DASHBOARD                   -->
      <!-- ---------------------------------------- -->
      <div v-if="activeTab === 'Dashboard'" class="view-section">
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

        <!-- Inventory Grid -->
        <section class="inventory-section">
          <div class="section-header">
            <div>
              <h3>Store Inventory</h3>
              <span class="item-count">{{ processedInventory.length }} Products Found</span>
            </div>
            
            <div class="controls">
              <select v-model="sortBy" class="sort-select">
                <option value="alphabetical">Sort: Alphabetical (A-Z)</option>
                <option value="category">Sort: By Category</option>
                <option value="expiry">Sort: Nearest Expiration</option>
              </select>
            </div>
          </div>
          
          <div class="product-grid">
            <div v-for="item in processedInventory" :key="item.id" :class="['prod-card', { 'low-stock-border': item.stock <= 5, 'out-of-stock': item.stock === 0 }]">
              <div class="prod-image">
                <img v-if="item.image" :src="item.image" />
                <span v-else class="img-placeholder">📦</span>
                <span class="stock-badge" :class="{ 'bad': item.stock <= 5 }">{{ item.stock }} Lf</span>
              </div>
              <div class="prod-details">
                <span class="grab-category">{{ item.category }}</span>
                <h4>{{ item.name }}</h4>
                <p class="price">₱ {{ item.price }}</p>
                <p class="expiry-text" v-if="sortBy === 'expiry'">Exp: {{ item.expiry }}</p>
              </div>
            </div>
            
            <div v-if="processedInventory.length === 0" class="empty-state">
              <p>No products match your search.</p>
            </div>
          </div>
        </section>
      </div>

      <!-- ---------------------------------------- -->
      <!-- VIEW 2: POS TERMINAL                     -->
      <!-- ---------------------------------------- -->
      <div v-if="activeTab === 'POS Terminal'" class="view-section pos-layout">
        <section class="inventory-section">
          <div class="section-header">
            <h3>Point of Sale</h3>
            <span class="item-count">Select items to sell</span>
          </div>
          <div class="product-grid pos-grid">
            <div v-for="item in processedInventory" :key="'pos'+item.id" class="prod-card pos-card">
              <div class="prod-details">
                <h4>{{ item.name }}</h4>
                <p class="price">₱ {{ item.price }}</p>
                <p class="stock-text">Stock: {{ item.stock }}</p>
                <button @click="sellItem(item)" :disabled="item.stock === 0" class="btn-sell">
                  {{ item.stock === 0 ? 'Out of Stock' : 'Sell Item' }}
                </button>
              </div>
            </div>
          </div>
        </section>

        <!-- POS Sidebar -->
        <aside class="recent-sales-sidebar">
          <div class="recent-sales">
            <h3>Recent Transactions</h3>
            <div v-for="tx in transactions" :key="tx.id" class="tx-row">
              <span class="tx-time">{{ tx.time }}</span>
              <span class="tx-item">{{ tx.item }}</span>
              <span class="tx-amt">+₱{{ tx.price }}</span>
            </div>
          </div>
        </aside>
      </div>
    </main>

    <!-- ========================================== -->
    <!-- 3. MODALS (Popups)                         -->
    <!-- ========================================== -->
    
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

    <!-- Edit Profile Modal -->
    <div v-if="showProfileModal" class="modal-overlay" @click.self="showProfileModal = false">
      <div class="modal-content profile-modal">
        <div class="modal-header">
          <h3>Edit Profile</h3>
          <button class="btn-close" @click="showProfileModal = false">✕</button>
        </div>
        
        <div class="avatar-preview-box">
          <div class="avatar large-avatar">{{ tempInitials }}</div>
        </div>

        <div class="input-group">
          <label>FULL NAME</label>
          <input type="text" v-model="editForm.name" class="form-input" placeholder="Enter your name">
        </div>

        <!-- Locked Role Field for Security Demo -->
        <div class="input-group">
          <label>ACCOUNT ROLE <span class="locked-badge">🔒 Locked</span></label>
          <input type="text" :value="userRole" class="form-input locked-input" disabled title="Only Super Admins can change roles.">
          <p class="hint-text">Contact a System Administrator to request a role change.</p>
        </div>
        
        <button class="btn-primary full-width" @click="saveProfile">Save Changes</button>
      </div>
    </div>

  </div>
</template>

<script setup>
import { ref, computed, reactive, onMounted } from 'vue';
import { useRouter } from 'vue-router';
import { api } from '../api';

// --- UI STATE ---
const tabs = ['Dashboard', 'POS Terminal', 'Inventory', 'History'];
const activeTab = ref('Dashboard');
const showAddModal = ref(false);
const uploadPreview = ref(null);
const router = useRouter();

const addProductForm = reactive({
  name: '',
  price: null,
  stock: null,
  category: 'GROCERY',
  detail_value: ''
});

const addProductFeedback = reactive({ message: '', type: '' });
const addProductLoading = ref(false);

const getTabIcon = (tab) => {
  const icons = { 'Dashboard': '📊', 'POS Terminal': '🛒', 'Inventory': '📦', 'History': '🕒' };
  return icons[tab] || '•';
};

// --- USER PROFILE STATE ---
const userName = ref("Aling Nena");
const userRole = ref("Administrator");
const showProfileModal = ref(false);

const computedInitials = computed(() => {
  const names = userName.value.trim().split(' ');
  if (names.length >= 2) return (names[0][0] + names[1][0]).toUpperCase();
  if (names.length === 1 && names[0]) return names[0].substring(0, 2).toUpperCase();
  return "??";
});

const editForm = reactive({ name: '' });
const tempInitials = computed(() => {
  const names = editForm.name.trim().split(' ');
  if (names.length >= 2) return (names[0][0] + names[1][0]).toUpperCase();
  if (names.length === 1 && names[0]) return names[0].substring(0, 2).toUpperCase();
  return "??";
});

const openProfileEdit = () => {
  editForm.name = userName.value;
  showProfileModal.value = true;
};

const saveProfile = () => {
  if (editForm.name.trim()) {
    userName.value = editForm.name;
  }
  showProfileModal.value = false;
};


// --- STORE DATA ---
const cashDrawer = ref(2450.75);
const searchQuery = ref('');
const sortBy = ref('alphabetical');
const transactions = ref([
  { id: 101, time: '10:45 AM', item: 'Coke 1.5L', price: 65 },
  { id: 102, time: '10:42 AM', item: 'Lucky Me', price: 15 }
]);

const grabCategories = [
  "Quick Meals & Staples", "Snacks & Sweets", "Beverages", 
  "Dairy, Eggs & Chilled", "Personal Care", "Home Essentials"
];

const inventory = ref([
  { id: 1, name: 'Lucky Me Pancit Canton', price: 15, stock: 4, category: 'Quick Meals & Staples', expiry: '2026-05-15', image: null },
  { id: 2, name: 'Coke 1.5L', price: 65, stock: 12, category: 'Beverages', expiry: '2027-01-01', image: null },
  { id: 3, name: 'Bear Brand 150g', price: 55, stock: 2, category: 'Dairy, Eggs & Chilled', expiry: '2026-05-20', image: null },
  { id: 4, name: 'Skyflakes 10s', price: 55, stock: 20, category: 'Snacks & Sweets', expiry: '2026-12-01', image: null },
  { id: 5, name: 'SafeGuard White', price: 42, stock: 8, category: 'Personal Care', expiry: '2028-01-01', image: null }
]);

// --- SORTING AND FILTERING LOGIC ---
const processedInventory = computed(() => {
  let result = [...inventory.value];

  if (searchQuery.value) {
    const q = searchQuery.value.toLowerCase();
    result = result.filter(item => 
      item.name.toLowerCase().includes(q) || 
      item.category.toLowerCase().includes(q)
    );
  }

  if (sortBy.value === 'alphabetical') {
    result.sort((a, b) => a.name.localeCompare(b.name));
  } else if (sortBy.value === 'category') {
    result.sort((a, b) => a.category.localeCompare(b.category));
  } else if (sortBy.value === 'expiry') {
    result.sort((a, b) => new Date(a.expiry) - new Date(b.expiry));
  }

  return result;
});

// --- DASHBOARD ALERTS LOGIC ---
const lowStockItems = computed(() => inventory.value.filter(i => i.stock <= 5 && i.stock > 0));
const nearExpiryItems = computed(() => {
  const thirtyDaysOut = new Date(new Date().getTime() + (30 * 24 * 60 * 60 * 1000));
  return inventory.value.filter(i => new Date(i.expiry) <= thirtyDaysOut);
});

// --- POS TRANSACTION LOGIC ---
const sellItem = (item) => {
  if (item.stock > 0) {
    item.stock--; 
    cashDrawer.value += item.price;
    transactions.value.unshift({
      id: Date.now(),
      time: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' }),
      item: item.name,
      price: item.price
    });
  }
};

const logout = () => {
  router.push('/login');
};

const setAddProductFeedback = (message, type = 'error') => {
  addProductFeedback.message = message;
  addProductFeedback.type = type;
};

const validateAddProductForm = () => {
  if (!addProductForm.name.trim()) {
    setAddProductFeedback('Product name is required.', 'error');
    return false;
  }
  if (addProductForm.price === null || addProductForm.price <= 0) {
    setAddProductFeedback('Price must be greater than zero.', 'error');
    return false;
  }
  if (addProductForm.stock === null || addProductForm.stock < 0) {
    setAddProductFeedback('Stock quantity must be zero or greater.', 'error');
    return false;
  }
  if (!addProductForm.detail_value || !addProductForm.detail_value.toString().trim()) {
    setAddProductFeedback('Expiration date or warranty value is required.', 'error');
    return false;
  }
  return true;
};

const loadProducts = async () => {
  try {
    const response = await api.get('/api/products');
    inventory.value = response.data.products.map((item) => ({
      id: item.prod_id,
      name: item.name,
      price: item.price,
      stock: item.stock_qty,
      category: item.category,
      expiry: item.category === 'GROCERY' ? item.detail_value : '',
      image: null
    }));
  } catch (err) {
    console.warn('Could not load backend products:', err);
  }
};

const registerProduct = async () => {
  if (!validateAddProductForm()) {
    return;
  }

  addProductLoading.value = true;
  setAddProductFeedback('', '');

  try {
    const response = await api.post('/api/products', {
      name: addProductForm.name,
      price: addProductForm.price,
      stock: addProductForm.stock,
      category: addProductForm.category,
      detail_value: addProductForm.detail_value
    });
    setAddProductFeedback(response.data.message || 'Product saved successfully.', 'success');
    await loadProducts();
    addProductForm.name = '';
    addProductForm.price = null;
    addProductForm.stock = null;
    addProductForm.category = 'GROCERY';
    addProductForm.detail_value = '';
    uploadPreview.value = null;
    showAddModal.value = false;
  } catch (err) {
    const message = err.response?.data?.message || 'Failed to submit product.';
    setAddProductFeedback(message, 'error');
  } finally {
    addProductLoading.value = false;
  }
};

onMounted(() => {
  loadProducts();
});

// --- MOCK IMAGE UPLOAD LOGIC ---
const handleMockUpload = (e) => {
  const file = e.target.files[0];
  if (file) {
    const reader = new FileReader();
    reader.onload = (event) => { uploadPreview.value = event.target.result; };
    reader.readAsDataURL(file);
  }
};
</script>

<style scoped>
/* ==========================================
   GLOBAL OVERRIDES & ESCAPE HATCH
   ========================================== */
:global(#app), :global(body) { margin: 0 !important; padding: 0 !important; max-width: 100% !important; overflow-x: hidden; }

.dashboard-wrapper { position: fixed; top: 0; left: 0; right: 0; bottom: 0; display: flex; background: #f1f4f1; font-family: 'Inter', system-ui, sans-serif; color: #2d3436; z-index: 9999; }

/* ------------------------------------------
   SIDEBAR & NAV
   ------------------------------------------ */
.sidebar { width: 260px; background: #4a8a4a; color: white; display: flex; flex-direction: column; padding: 30px 20px; flex-shrink: 0; }
.logo-section { display: flex; align-items: center; gap: 15px; margin-bottom: 50px; }
.logo-container { width: 45px; height: 45px; background: rgba(255,255,255,0.2); border-radius: 12px; display: flex; align-items: center; justify-content: center; font-size: 24px; }
.brand-name { font-size: 20px; font-weight: 800; margin: 0; letter-spacing: -0.5px; }
.brand-tagline { font-size: 9px; font-weight: 600; opacity: 0.8; margin: 0; letter-spacing: 1px; }

.nav-links { flex: 1; }
.nav-item { padding: 14px 18px; margin-bottom: 8px; border-radius: 10px; cursor: pointer; font-weight: 600; transition: 0.3s; display: flex; align-items: center; gap: 12px; opacity: 0.8; }
.nav-item.active { background: rgba(255,255,255,0.2); opacity: 1; font-weight: bold; }
.nav-item:hover { opacity: 1; }

.user-profile { display: flex; align-items: center; gap: 12px; padding: 15px 10px; border-top: 1px solid rgba(255,255,255,0.1); cursor: pointer; border-radius: 10px; transition: 0.2s; }
.user-profile:hover { background: rgba(255,255,255,0.1); }
.edit-icon { font-size: 12px; opacity: 0; transition: 0.2s; margin-left: 5px; }
.user-profile:hover .edit-icon { opacity: 1; }

.sidebar-logout { width: 100%; padding: 12px 18px; margin-top: 20px; border: none; border-radius: 12px; background: #dc3545; color: white; font-weight: 700; cursor: pointer; transition: background 0.2s; }
.sidebar-logout:hover { background: #c82333; }

.avatar { width: 40px; height: 40px; background: #3b733b; border-radius: 50%; display: flex; align-items: center; justify-content: center; font-weight: bold; font-size: 14px; color: white; }
.user-name { font-weight: 700; margin: 0; font-size: 14px; }
.user-role { font-size: 11px; opacity: 0.7; margin: 0; }

/* ------------------------------------------
   MAIN LAYOUT & TOP BAR
   ------------------------------------------ */
.main-content { flex: 1; padding: 30px 40px; overflow-y: auto; }
.top-bar { display: flex; justify-content: space-between; align-items: center; margin-bottom: 35px; gap: 20px; }
.search-bar input { width: 400px; padding: 14px 20px; border-radius: 12px; border: 1px solid #ddd; outline: none; background: white; }
.top-bar-actions { display: flex; align-items: center; gap: 20px; }
.cash-drawer { background: white; padding: 12px 25px; border-radius: 15px; display: flex; align-items: center; gap: 15px; box-shadow: 0 4px 15px rgba(0,0,0,0.05); border: 2px solid #4a8a4a; }
.cash-text label { font-size: 10px; font-weight: 800; color: #888; display: block; }
.cash-text span { font-size: 18px; font-weight: 800; color: #4a8a4a; }

/* ------------------------------------------
   ALERTS
   ------------------------------------------ */
.alerts-container { display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 20px; margin-bottom: 35px; }
.alert-card { display: flex; align-items: center; gap: 20px; padding: 20px; border-radius: 15px; color: white; }
.alert-card.danger { background: #ff4757; }
.alert-card.warning { background: #ffa502; }
.alert-icon { font-size: 30px; }
.alert-info h4 { margin: 0; font-size: 18px; }
.alert-info p { margin: 5px 0 0 0; font-size: 13px; opacity: 0.9; }

/* ------------------------------------------
   INVENTORY GRID
   ------------------------------------------ */
.section-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 20px; }
.section-header h3 { margin: 0; font-size: 22px; font-weight: 800; }
.item-count { font-size: 13px; color: #888; font-weight: 600; }
.sort-select { padding: 10px 15px; border-radius: 10px; border: 1px solid #ddd; background: white; font-weight: bold; color: #4a8a4a; outline: none; cursor: pointer; }
.btn-primary { background: #4a8a4a; color: white; border: none; padding: 12px 24px; border-radius: 10px; font-weight: bold; cursor: pointer; transition: 0.2s; white-space: nowrap; }
.btn-primary:hover { background: #3b733b; }
.full-width { width: 100%; margin-top: 15px; }

.product-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(220px, 1fr)); gap: 20px; }
.prod-card { background: white; border-radius: 18px; padding: 15px; border: 1px solid transparent; display: flex; flex-direction: column; }
.low-stock-border { border-color: #ff4757; }
.out-of-stock { opacity: 0.6; grayscale: 1; }

.prod-image { height: 160px; background: #f8f9fa; border-radius: 12px; margin-bottom: 15px; position: relative; display: flex; align-items: center; justify-content: center; }
.prod-image img { width: 100%; height: 100%; object-fit: contain; }
.img-placeholder { font-size: 40px; }
.stock-badge { position: absolute; top: 10px; right: 10px; background: #4a8a4a; color: white; padding: 4px 10px; border-radius: 8px; font-size: 10px; font-weight: 800; }
.stock-badge.bad { background: #ff4757; }

.grab-category { font-size: 10px; color: #4a8a4a; font-weight: 800; text-transform: uppercase; }
.prod-details h4 { margin: 8px 0; font-size: 16px; line-height: 1.3; }
.price { font-weight: 800; color: #2d3436; font-size: 18px; margin: 0; }
.expiry-text { font-size: 11px; color: #f39c12; font-weight: bold; margin-top: 8px; }
.empty-state { grid-column: 1 / -1; text-align: center; padding: 40px; color: #888; font-style: italic; }

/* ------------------------------------------
   POS SYSTEM
   ------------------------------------------ */
.pos-layout { display: grid; grid-template-columns: 1fr 350px; gap: 30px; }
.pos-card { justify-content: space-between; }
.stock-text { font-size: 12px; color: #888; margin: 5px 0 15px 0; }
.btn-sell { width: 100%; padding: 10px; background: #2d3436; color: white; border: none; border-radius: 8px; cursor: pointer; font-weight: bold; }
.btn-sell:disabled { background: #ccc; cursor: not-allowed; }

.recent-sales-sidebar { background: white; padding: 25px; border-radius: 20px; box-shadow: 0 4px 15px rgba(0,0,0,0.03); height: fit-content; }
.recent-sales h3 { margin: 0 0 20px 0; font-size: 18px; }
.tx-row { display: flex; justify-content: space-between; align-items: center; padding: 12px 0; border-bottom: 1px solid #f1f1f1; }
.tx-time { font-size: 11px; color: #aaa; }
.tx-item { font-size: 13px; font-weight: 600; flex: 1; margin-left: 10px; }
.tx-amt { font-size: 13px; font-weight: 800; color: #4a8a4a; }

/* ------------------------------------------
   MODALS & FORMS
   ------------------------------------------ */
.modal-overlay { position: fixed; top: 0; left: 0; width: 100vw; height: 100vh; background: rgba(0,0,0,0.5); display: flex; align-items: center; justify-content: center; z-index: 10000; }
.modal-content { background: white; width: 450px; padding: 30px; border-radius: 20px; box-shadow: 0 10px 40px rgba(0,0,0,0.2); }
.modal-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 25px; }
.modal-header h3 { margin: 0; font-size: 20px; font-weight: 800; }
.btn-close { background: none; border: none; font-size: 20px; cursor: pointer; color: #888; }
.input-group { margin-bottom: 20px; }
.input-group label { display: block; font-size: 10px; font-weight: 800; color: #888; margin-bottom: 8px; }
.upload-zone { height: 140px; border: 2px dashed #ddd; border-radius: 12px; display: flex; align-items: center; justify-content: center; cursor: pointer; overflow: hidden; background: #f9f9f9; }
.preview-img { width: 100%; height: 100%; object-fit: cover; }
.form-input, .form-select { width: 100%; padding: 12px; border-radius: 10px; border: 1px solid #ddd; outline: none; box-sizing: border-box; }

/* Edit Profile Modal Additions */
.avatar-preview-box { display: flex; justify-content: center; margin-bottom: 25px; }
.large-avatar { width: 80px; height: 80px; font-size: 28px; }

/* Locked Input Styles */
.locked-input { background-color: #f5f5f5 !important; color: #999 !important; cursor: not-allowed; border-color: #eee !important; }
.locked-badge { color: #e74c3c; font-size: 9px; background: #fdf0ed; padding: 2px 6px; border-radius: 4px; margin-left: 5px; }
.hint-text { font-size: 10px; color: #aaa; margin-top: 5px; font-style: italic; }
</style>