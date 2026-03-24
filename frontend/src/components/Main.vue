<script setup >
import { ref } from 'vue'
defineProps(['todos'])
const emit = defineEmits(['add-todo', 'delete-todo', 'toggle-todo'])
const newTodoTitle = ref('')
const onAdd = () => {
  if (!newTodoTitle.value) return;
  emit('add-todo', newTodoTitle.value) 
  newTodoTitle.value = ''
}
const question = ref("Co trzeba zrobić?")
const dodaj = ref(" Dodaj")
const usun = ref("Usuń")
</script>

<template>
<main>
    <section>
     <div>
      <input v-model="newTodoTitle" @keyup.enter="onAdd" :placeholder="question" />
      <button @click="onAdd">{{dodaj}}</button>
    </div>
    </section>

    <section>
    <ul>
      <li v-for="todo in todos" :key="todo.id">
        <input type="checkbox" :checked="todo.completed" @change="$emit('toggle-todo', todo)"/>
        <span :class="{'is-completed': todo.completed}">{{ todo.title }}</span>
        <button @click="$emit('delete-todo', todo.id)">{{usun}}</button>
      </li>
    </ul>
    </section>
</main>
</template>

<style scoped>
main {
    background: #CCD6D9;
    max-width:90%;
    border-radius:0 15px 0 15px;
    padding:35px;
    display:flex;
    flex-direction:column;
    align-items:center;
    gap:10px;
}

section {
    display: flex;
    width:100%;
    flex-direction:column;
    gap:10px;
    margin-bottom:25px;
}

div {
    display: flex;
     gap: 10px; 
     margin-bottom: 20px;
    }

input{
    flex: 1; 
    padding: 10px;
}
button{
    padding: 10px 20px; 
    cursor: pointer; 
    background: #42b983; 
    color: white; 
    border: none;
}
ul {
    list-style: none; 
    padding: 15px;
}
li{
    padding: 10px; 
    border-bottom: 1px solid #eee; 
    display: flex; 
    align-items: center;
    justify-content: space-between;
}
li input[type="checkbox"]{
    margin-left: 15px; 
    cursor: pointer;
    flex-shrink: 0;
}
li span{
    flex-grow: 1;
    text-align: left;
}
li button{
    margin-left:15px; 
    padding: 5px 10px; 
    cursor: pointer; 
    background: #42b983; 
    color: white; 
    border: none;
}
.is-completed {
    text-decoration: line-through;
    color: rgb(80, 70, 70);
}
</style>