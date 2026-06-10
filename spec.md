# spec.md — API de Tareas Pendientes
**Nivel:** 1 — Especificación de negocio  
**Metodología:** Spec-Driven Development (SDD)

> **¿Qué define este archivo?**  
> El *qué* y el *por qué*. No habla de tecnología. Solo describe el problema de negocio, los requisitos funcionales y los criterios de aceptación.

---

## Descripción del problema

Los usuarios necesitan una forma de gestionar sus tareas diarias a través de una API. Actualmente no tienen un sistema centralizado, lo que provoca que olviden tareas importantes o no puedan marcarlas como completadas.

**Objetivo:** Proveer una API que permita crear, consultar, completar y eliminar tareas personales.

---

## Requisitos funcionales

| ID    | Descripción                                              |
|-------|----------------------------------------------------------|
| RF-01 | El usuario puede crear una tarea con título y descripción |
| RF-02 | El usuario puede listar todas sus tareas                 |
| RF-03 | El usuario puede marcar una tarea como completada        |
| RF-04 | El usuario puede eliminar una tarea                      |

---

## Reglas de negocio

| ID    | Regla                                                       |
|-------|-------------------------------------------------------------|
| RN-01 | El título de una tarea es obligatorio                       |
| RN-02 | Una tarea completada no puede volver a estado pendiente     |
| RN-03 | No se puede completar una tarea que ya está completada      |

---

## Criterios de aceptación

**CA-01 — Crear tarea:**  
*Dado* que el usuario envía título y descripción válidos,  
*cuando* llama al endpoint de creación,  
*entonces* la tarea se registra con estado `pendiente` y se retorna con su ID asignado.

**CA-02 — Listar tareas:**  
*Dado* que existen tareas registradas,  
*cuando* el usuario solicita la lista,  
*entonces* recibe todas las tareas con su estado actual.

**CA-03 — Completar tarea:**  
*Dado* que existe una tarea en estado `pendiente`,  
*cuando* el usuario la marca como completada,  
*entonces* su estado cambia a `completada` y no puede revertirse (RN-02).

**CA-04 — Eliminar tarea:**  
*Dado* que existe una tarea,  
*cuando* el usuario la elimina,  
*entonces* deja de aparecer en la lista.

**CA-05 — Tarea ya completada:**  
*Dado* que una tarea ya tiene estado `completada`,  
*cuando* el usuario intenta completarla de nuevo,  
*entonces* el sistema retorna un error 422.
