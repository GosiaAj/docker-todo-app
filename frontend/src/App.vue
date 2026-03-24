<script setup>
import { ref, onMounted } from 'vue'
import axios from 'axios'
import Header from './components/Header.vue'
import Footer from './components/Footer.vue'
import Main from './components/Main.vue'

const todos = ref([])
const newTodoTitle = ref('')

// Pobieranie zadań z FastAPI
const fetchTodos = async () => {
  try {
    const response = await axios.get('http://localhost:8000/todos')
    todos.value = response.data
  } catch (error) {
    console.error("Błąd pobierania:", error)
  }
}

// Wysyłanie nowego zadania do FastAPI
const addTodo = async (titleFromComponent) => {
  if (!titleFromComponent) return;
  try {
    await axios.post('http://localhost:8000/todos', {
      title: titleFromComponent,
      completed: false
    });
    await fetchTodos();
  } catch (error) {
    console.error("Błąd dodawania:", error)
  }
}

const toggleTodo = async (todo) => {
  try {
    await axios.put(`http://localhost:8000/todos/${todo.id}`, {
      title: todo.title,
      completed: !todo.completed 
    })
    await fetchTodos() 
  } catch (error) {
    console.error("Błąd aktualizacji:", error)
  }
}

//Funkcja usuwania 
const deleteTodo = async (id) => {
  try {
    await axios.delete(`http://localhost:8000/todos/${id}`)
    await fetchTodos() 
  } catch (error) {
    console.error("Błąd usuwania:", error)
  }
}

onMounted(fetchTodos)
</script>

<template>
  <Header/>
  <Main
  :todos="todos"
  @add-todo="addTodo"
  @toggle-todo="toggleTodo"
  @delete-todo="deleteTodo"
  />
  <Footer/>
</template>