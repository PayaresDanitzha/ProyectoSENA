INVESTIGACION:DIAGRAMAS DE CLASES1. 
¿Qué es un diagrama de clases?
Es un diagrama de UML que muestra las clases de un sistema, sus atributos, sus métodos y cómo se relacionan entre ellas. Es como el plano de un programa antes de programarlo.
.2. ¿Para qué sirve?Para entender cómo está organizado el sistema.
.Para ver qué clases existen y qué hace cada una.
.Para evitar errores antes de escribir código.
.Para que todo el equipo entienda lo mismo.
.3.Elementos de una clase.
Una clase se dibuja en un rectángulo con 3 partes:
Nombre: Ejemplo: EstudianteAtributos: Ejemplo: nombre, ficha, edadMétodos: 
Ejemplo: matricular(), consultarNota()
.4.Relaciones entre clasesAsociación: Una clase usa a otra.
 Ejemplo: Estudiante - se matricula en - CursoHerencia: Una clase hereda de otra. Ejemplo: Persona -> EstudianteAgregación: Una clase tiene a otra, pero pueden existir solas. Ejemplo: Curso tiene EstudiantesComposición: Una clase depende de otra para existir. Ejemplo: Casa tiene Habitación5. .5.Ejemplo aplicado al SENAClase Persona: nombre, documento / método: registrar()Clase Estudiante :hereda de Persona: ficha, programa / método: verNotas()
 :Clase Instructor hereda de Persona: especialidad / método: calificar()Clase Curso:
 : nombre, ficha / método: agregarEstudiante()
 .6. Conclusión:
El diagrama de clases me ayuda a organizar mejor mis programas, porque antes de programar ya sé qué clases voy a crear, qué datos van a tener y cómo se relacionan.