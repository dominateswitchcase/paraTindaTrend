// This is the main entry point of the application, serving as the authentication portal for admins.
// It features a sidebar with branding and a form for login and registration, providing feedback based on user actions.
//THIS IS THE START UP OF THE CODE

//FIX THE LAYOUT INTO FULL SCREEN


<template>
  <div class="window-wrapper">
    <div class="window-container">

      <aside class="sidebar">
        
        <div class="logo-placeholder">
          <div class="paratinda-logo">
              <img src="C:\Users\user\Documents\GitHub\paraTindaTrend\paratinda-ui\paratinda-ui\src\components\icons\CSDC105.png" alt="My Logo">
          </div>
          <div class="logo-text">ParaTinda</div>
          <div class="logo-subtext">Store Management System</div>
        </div>

        <nav class="nav-menu" v-if="$route.path !== '/'">
          <router-link to="/dashboard" class="nav-link">Admin Portal</router-link>
          <router-link to="/add-product" class="nav-link">Add New Product</router-link>
        </nav>

        <div class="exit-container" v-if="$route.path !== '/'">
          <button class="btn-exit">Exit System</button>
        </div>

      </aside>

      <main class="content-area">
        <div class="router-wrapper">
          <router-view />
        </div>
      </main>

    </div>
  </div>
</template>

<style scoped>

.paratinda-logo img {
  width: 200px;
  height: 100px;
  margin-bottom: 10px;
}
.window-container {
  width: 700px;
  height: 450px;
}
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
  padding-top: 80px;
  flex-shrink: 0;
}

.logo-placeholder { display: flex; flex-direction: column; align-items: center; text-align: center; margin-bottom: 40px; }
.image-wrapper { width: 180px; height: 100px; background-color: #2c5c2c; border-radius: 4px; margin-bottom: 20px; overflow: hidden; }
.placeholder-image { width: 100%; height: 100%; background: linear-gradient(to bottom right, #4a9c4a, #2c5c2c); }
.brand-text-group { display: flex; flex-direction: column; align-items: center; }
.brand-title { font-size: 28px; font-weight: 800; margin: 0; letter-spacing: -0.5px; }
.brand-subtitle { color: rgba(255, 255, 255, 0.8); font-weight: 700; text-transform: uppercase; letter-spacing: 0.15em; font-size: 10px; margin-top: 5px; }

.nav-menu { width: 80%; display: flex; flex-direction: column; gap: 10px; }
.nav-link { padding: 12px; color: rgba(255,255,255,0.7); text-decoration: none; font-weight: 600; font-size: 14px; text-align: center; border-radius: 6px; transition: all 0.2s; }
.nav-link:hover { background-color: rgba(255,255,255,0.05); }
.nav-link.router-link-active { background-color: rgba(255,255,255,0.1); color: white; }

.exit-container { margin-top: auto; margin-bottom: 80px; width: 80%; }
.btn-exit { width: 100%; padding: 12px; background: transparent; color: rgba(255,255,255,0.6); border: 1px solid rgba(255,255,255,0.2); border-radius: 6px; cursor: pointer; transition: all 0.2s;}
.btn-exit:hover { background-color: rgba(255,255,255,0.1); }
.sidebar-footer { position: absolute; bottom: 20px; left: 20px; font-size: 10px; display: flex; align-items: center; gap: 10px; opacity: 0.7; letter-spacing: 1px; }
.footer-logo { display: inline-flex; justify-content: center; align-items: center; width: 24px; height: 24px; background: #111; color: white; border-radius: 50%; font-weight: bold; }

.content-area { flex: 1; display: flex; flex-direction: column; position: relative; overflow-y: auto; }
.router-wrapper { flex: 1; display: flex; align-items: center; justify-content: center; }

@media (max-width: 992px) {
  .window-container {
    flex-direction: column; 
  }

  .sidebar {
    width: 100%;
    height: auto;
    padding: 15px 20px;
    flex-direction: row; 
    justify-content: space-between; 
    align-items: center;
  }

  .logo-placeholder {
    margin-bottom: 0;
    display: flex;
    flex-direction: row;
    align-items: center;
    gap: 15px; 
    text-align: left;
  }

  .image-wrapper {
    width: 40px; 
    height: 40px;
    margin-bottom: 0;
    border-radius: 8px;
  }

  .brand-text-group {
    align-items: flex-start; 
  }

  .brand-title {
    font-size: 20px;
  }

  .brand-subtitle {
    font-size: 8px;
    margin-top: 2px;
  }

  .sidebar-footer, .exit-container {
    display: none;
  }

  .nav-menu {
    width: auto;
    flex-direction: row;
    gap: 10px;
  }

  .nav-link {
    padding: 8px 12px;
    font-size: 12px;
  }

  .content-area {
    padding: 0; 
  }
}
</style>