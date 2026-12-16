// Menú en móvil y bloques de soluciones que se revelan al pulsar
document.querySelector('.menu-btn')?.addEventListener('click', () => document.querySelector('.topnav').classList.toggle('open'));
document.querySelectorAll('.oculto').forEach(b => {
  b.title = 'Pulsa para ver la solución';
  b.addEventListener('click', () => b.classList.add('ver'), { once: true });
});
