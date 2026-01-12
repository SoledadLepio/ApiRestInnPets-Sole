// Navigation
function navigateToScreen(screenId) {
    // 1. Ocultar todas las pantallas
    document.querySelectorAll('.screen').forEach(screen => {
        screen.classList.remove('active');
    });
    
    // 2. Mostrar la elegida
    document.getElementById(screenId)?.classList.add('active');
    
    // 3. Actualizar menú lateral
    document.querySelectorAll('.sidebar-menu-item').forEach(item => {
        item.classList.remove('active');
    });
    // Buscar el botón que llama a esta pantalla y activarlo
    const activeBtn = document.querySelector(`[onclick="navigateToScreen('${screenId}')"]`);
    if(activeBtn) activeBtn.classList.add('active');
    
    // 4. TRUCO: Guardar en la URL sin recargar (Hash)
    window.location.hash = screenId;
    
    // Scroll arriba
    window.scrollTo(0, 0);
}

// Modal functions
function openModal(modalId) {
    document.getElementById(modalId)?.classList.add('active');
}

function closeModal(modalId) {
    document.getElementById(modalId)?.classList.remove('active');
}

// Inicializar
document.addEventListener('DOMContentLoaded', function() {
    console.log('InnPets Admin Panel Loaded');
    
    // LEER LA URL: Si hay un #users, ir directo ahí
    const hash = window.location.hash.substring(1); // quita el #
    if (hash) {
        navigateToScreen(hash);
    }
});