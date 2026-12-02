<script setup lang="ts">
import { homePage } from '~/data'
</script>

<template>
  <div class="container mx-auto">
    <div class="grid grid-cols-1 items-center sm:grid-cols-2 sm:items-start">
      <div class="px-6">
        <h1 class="text-black dark:text-zinc-300 font-semibold leading-tight text-4xl md:text-5xl my-5">
          {{ homePage.title }}
        </h1>
        <p class="dark:text-zinc-300">
          {{ homePage.description }}
        </p>
      </div>
      <div class="w-full max-w-sm justify-self-center px-6 sm:ml-auto sm:max-w-none sm:justify-self-end sm:pt-4">
        <HeroTeaser seed="home" />
      </div>
    </div>
  </div>
</template>
