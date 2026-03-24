<script setup>
import {ref} from 'vue'
const author = ref("Gosia")
const year = ref("2026")

</script>

<template>
    <footer>
        Created by <span>{{author}}</span> &copy; {{year}}
    </footer>
</template>

<style scoped>
footer {
    position:fixed;
    margin: 0 auto;
    bottom:0;
    text-align:center;
    color:#162225;
    padding-bottom:20px;
}

span{
    font-family: cursive;
}

</style>