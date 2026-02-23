# SmartAlert

**SmartAlert** es una solución de software desarrollada en Python diseñada para centralizar y automatizar la gestión de alertas críticas en un entorno corporativo. El sistema permite que diferentes departamentos se suscriban a eventos globales y reciban notificaciones personalizadas a través de diversos canales (Email, SMS).

## Problema y Solución
En muchas empresas, la comunicación ante fallos técnicos es lenta y fragmentada. SmartAlert resuelve esto mediante una arquitectura **reactiva** y **desacoplada**, asegurando que la información llegue a los responsables adecuados de forma instantánea.

## Patrones de Diseño Aplicados

Para garantizar que el sistema sea escalable y profesional, se implementaron dos patrones de diseño fundamentales:

1.  **Observer (Observador):** * **Ubicación:** `Observer.py` y `Departament.py`.
    * **Propósito:** Permite que los departamentos actúen como "oyentes" del sistema central. Cuando ocurre una alerta, el sistema notifica automáticamente a todos los departamentos suscritos sin que el núcleo del software necesite conocer los detalles internos de cada uno.

2.  **Factory Method (Método Fábrica):**
    * **Ubicación:** `Notifier.py`.
    * **Propósito:** Encapsula la creación de los objetos de notificación (Email, SMS). Esto permite que el sistema sea fácilmente extensible; si en el futuro se desea agregar notificaciones por WhatsApp o Slack, solo se debe añadir una nueva clase a la fábrica sin modificar el código existente.

## Estructura del Proyecto

* `Observer.py`: Contiene las interfaces y la lógica del sujeto (AlertSystem).
* `Notifier.py`: Contiene el Factory Method y las implementaciones de los canales de comunicación.
* `Departament.py`: Une ambos patrones, permitiendo que un departamento sea un observador que usa un notificador específico.
* `main.py`: Punto de entrada de la aplicación que ejecuta la simulación de un fallo crítico.

## Requisitos Técnicos

* **Lenguaje:** Python 3.8 o superior.
* **Librerías:** No requiere librerías externas (usa módulos estándar de Python como `abc`).


---
Desarrollado por **María Fernanda Paz Rodríguez**.
