<!-- //useless -->



<template>
  <div class="about">
    <h1>This is an about page</h1>
    <button class="btn-logout" @click="logout">Logout</button>
  </div>
</template>

<script>
export default {
  methods: {
    logout() {
      this.$router.push('/');
    }
  }
}
</script>

<style>
@media (min-width: 1024px) {
  .about {
    min-height: 100vh;
    display: flex;
    align-items: center;
    flex-direction: column;
  }
}

.btn-logout {
  margin-top: 20px;
  background: #f44336;
  color: white;
  border: 1px solid #d32f2f;
  padding: 10px 20px;
  cursor: pointer;
  border-radius: 4px;
}
</style>
