<script setup>
import {ref} from  'vue'
const title = ref("To Do List ")
</script>

<template>
    <header>
            <h1>{{title}}</h1>
    </header>
</template>

<style scoped>
header {
    color:#343738;
    margin-bottom:25px;
}
</style>



