# Contexto de Agente: FCUP Karting Manager

## Este documento define las reglas, el stack y la estructura para el desarrollo del sitio web de administración de datos y estadísticas de pilotos.

### 1. Stack Tecnológico

## El proyecto utiliza un conjunto de herramientas modernas para garantizar un rendimiento óptimo y una gestión de datos robusta:

    **Frontend:** HTML5 semántico para la estructura de la página y las vistas de eventos.

    **Lenguaje:** JavaScript moderno (ES6+) para la lógica del cliente y Node.js para el entorno del servidor.

    **Estilos:** Tailwind CSS para un diseño ágil y consistente, enfocado en una estética oscura y funcional.

    **Librerías:** JQuery para manipulaciones específicas del DOM y animaciones de la interfaz.

    **Base de Datos:** MySQL para el almacenamiento de equipos, pilotos, categorías, carreras, puntos y sanciones.

    **Autenticación:** Microservicio con FastAPI para la verificación segura de credenciales de usuario.

### 2. Convenciones de Código

## Para mantener la escalabilidad y limpieza del proyecto, se seguirán las siguientes normas:

    **Lógica de JS:** Priorizar el uso de arrow functions para mantener el contexto del this y escribir código más conciso.

    **Nomenclatura:** Uso de camelCase para variables y funciones en JavaScript, y kebab-case para clases de CSS.

    **Manejo de CSS:**
        Utilizar clases de Tailwind directamente en el HTML para el diseño estructural.

        Los estilos personalizados o complejos deben residir en un archivo styles.css dentro de una carpeta pública, evitando estilos en línea.

    Comentarios: Documentar brevemente la lógica de cálculo de puntos y asignación de categorías (Profesional, Evolution, Academy, Rookie, Titan).

### 3. Arquitectura del Proyecto

## La organización de archivos está pensada para separar la lógica de negocio de la presentación:

    /public: Contiene los archivos estáticos (imágenes de pistas, logotipos de equipos y el styles.css principal).

    /src/views: Archivos HTML divididos por secciones (Login, Schedule, Results, News, Teams, Store).

    /src/controllers: Lógica de Node.js para gestionar las peticiones de los administradores y el registro de datos.

    /src/models: Definición de las tablas de MySQL para pilotos, equipos y estadísticas de temporada.

    /api: Implementación de FastAPI para el sistema de inicio de sesión.

### 4. Reglas de Seguridad

## Es imperativo seguir estas directrices para proteger la integridad de los datos de la comunidad:

    **Prevención de Inyecciones:** Todas las consultas a la base de datos MySQL deben realizarse mediante sentencias preparadas (prepared statements) para evitar inyecciones SQL.

    **Validación de Credenciales:** El acceso al panel de control debe estar estrictamente mediado por el login de FastAPI.

    **Sanitización:** Validar y limpiar todos los datos ingresados por el administrador (tiempos, nombres de pilotos, puntos de sanción) antes de ser procesados o almacenados.

    **Manejo de Errores:** No exponer detalles técnicos de la base de datos o el servidor en los mensajes de error mostrados al usuario en el formulario de inicio de sesión.