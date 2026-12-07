# Gestión Logística 3PL
Proyecto de software para los procesos de gestión logística de terceros; facilitando la distribución de medicamentos.
## Autor: William David Garzón Quevedo (100223601)
## Institución: Universidad Corporación Universitaria Iberoamericana
## Programa: Ingeniería de Software
## Curso: Proyecto de Software

## Descripción del Problema
Desde el 2023, al transitar por el frente de los dispensarios de medicamentos asociados a las EPS, se han evidenciado largas filas de un extremo a otro, un fenómeno anormal donde a comparación de algunos años el usuario solo registraba su turno y en menos de media hora se recibía los medicamentos completos para tratar alguna condición médica; a comparación de hoy en día que los pacientes reciben más comprobantes de medicamentos pendientes que los propios medicamentos (Díaz, 2025).

La pregunta es quien es el principal responsable de la escases de los medicamentos que ha costado vidas, porque no solo, no se han suministrado los medicamentos no vitales sino no se suministran los medicamentos vitales para las enfermedades huérfanas y oncológicas; los medios de comunicación tradicionales como las mayores asociaciones comerciales en el país como lo es Fenalco, culpan directamente al gobierno nacional por el bajo incremento relacionado al giro del valor del UPC, la unidad de pago por capitación que anualmente reconoce un valor por cada usuario afiliado al sistema general de seguridad social para cumplir las prestaciones del plan de beneficios en salud, fijando un valor diario de $4.608 para el régimen contributivo y de $4.282 para el subsidiado datos tomados del año 2026 (Capital Inteligente, 2026); siendo este presupuesto girado a las EPS a través del Adres, la administradora de recursos para la salud y la cantidad es definida por el ministerio de la salud, teniendo en cuenta varios factores que impactan directamente el costo de la atención médica teniendo un crecimiento lento a lo acorde. Esta problemática sobre la dispensación correcta de los medicamentos, viene de otros factores incluso estatales antes del gobierno del 2022.

El sistema de dispensación de medicamentos es un gran engranaje donde unos dependen de otros, cuando uno de los actores participantes llega a fallar, falla toda la red. Referente al estado la demora en el giro del valor anual de UPC hacia EPS, ocasiona a la limitación financiera para cumplir sus obligaciones hacia los usuarios, pero estas mismas acarrean deudas acumuladas hacia las IPS, farmacéuticas y gestores logísticos; obligando a sus aliados a suspender los servicios brindados hasta que haya un arreglo financiero para sus reanudaciones; llevando la peor parte del proceso los usuarios (Capital Inteligente, 2026). 
La situación ha escalado al punto, que siete EPS están actualmente intervenidas por parte del gobierno nacional con constante monitoria por parte de la contraloría general de la república, el caso más reflejante de los problemas financieros de las EPS, está relacionado a la Nueva EPS donde la contraloría evidencia que entre diciembre del 2022 y marzo del 2025 la deuda de la entidad pasó de los $5,42 billones a los $21,37 billones, con el deterioro en su patrimonio de los $485.209 millones a un saldo en rojo de $6.25 billones; pasando por cuatro agentes interventores (Capital Inteligente, 2026).

Otros factores de la mala dispensación en medicamentos, se debe a que las farmacéuticas mediante estrategias de mercadeo para buscar la mayor necesidad hacia un producto, compra las patentes genéricas sobre una receta y en esa transición de monopolización, genera que un fármaco determinado sea escaso en sus anteriores presentaciones, hasta completar los empalmes técnicos y legales para la nueva distribución; mencionando que los fármacos genéricos al haber una escases en fármacos importados, por parte del gobierno no habido un impulso hacia los laboratorios nacionales con tal de aumentar la producción de recetas de alta demanda (Soleibe, 2025).
Añadido a ello, hay un exceso en la burocracia al registrar los productos ante el INVIMA durando seis meses la asignación de los nuevos registros sanitarios. La problemática en que se va a basar la solución de software a proponer es la efectiva gestión y trazabilidad en los procesos logísticos, donde aparte de las demandas financieras que necesitan los gestores logísticos de acuerdo a los incumplimientos de las EPS, hay el represamiento de la mercancía porque los registros se manejan mediante automatizaciones en Excel o SAP (Díaz, 2025).
Enfocándose más en Excel, esta herramienta brinda un repertorio variado para los cálculos matemáticos y la toma de decisiones solidas mediante el análisis de datos, existiendo el problema que las automatizaciones en Excel no permiten el trabajo sincrónico mediante la conexión por SharePoint, generando fallas en la seguridad de los datos suministrados y dispersión de la información entre los usuarios (Madden, 2022). En cuanto a SAP, esta herramienta se puede personalizar brindando la seguridad que no brinda Excel, pero para los trabajadores su curva de aprendizaje es complicada, perdurando una demanda exigente sobre las especificaciones puntuales hacia los equipos de cómputo donde se usara (Programas Informáticos, 2024).

## Objetivo General
Desarrollar y validar un producto mínimo viable sobre la logística de terceros para la dispensación de medicamentos de forma oportuna que centralice la información operacional, permitiendo controlar los procesos prioritarios del movimiento y alistamiento de las mercancías, facilitando la consulta y la trazabilidad transparente.

## Objetivos Específicos 
-	Identificar los requerimientos funcionales y no funcionales de los procesos logísticos seleccionados.
-	Diseñar la arquitectura de software, el modelo de datos y las interfaces necesarias para la gestión centralizada de la información.
-	Implementar tanto los módulos de autenticación de los usuarios como los módulos para los procesos de recepción a la bodega, movimientos, pedidos, alistamientos y despachos de las mercancías.
-	Permitir que se importen procesos anteriores realizados mediante Excel, organizando la información para que sea compatible con la estructura del sistema.
-	Evaluar el funcionamiento del producto mediante pruebas de funcionalidad, seguridad básica, integridad de datos y rendimiento.

## Alcance
El proyecto contempla el análisis, diseño, desarrollo y validación de un producto mínimo viable para la gestión de procesos logísticos de terceros, hacia la distribución de los productos fármacos tanto de necesidad vital como no vital. Permitiendo administrar los productos, controlar el inventario y seguir los pedidos realizados; para el cumplimiento oportuno de las entregas hacia los consumidores.

El sistema incluirá la autenticación de los usuarios, control de acceso según sus roles, trazabilidad de las operaciones e importación controlada de la información trabajada previamente mediante archivos con extensión CSV de Excel, siempre que se cumpla la estructura definida predispuesta por el desarrollable.

### Elementos Fuera del Alcance
Para el producto mínimo viable a desarrollar, solo se buscará que se cumpla los procesos logísticos de terceros básicos, por ello no se contempla el entrenamiento de modelos de Machine Learning y la integración con múltiples ERP.
Restricciones

•	Tiempo: el desarrollo estará limitado por un periodo de tiempo mayor a 2 meses con trabajo intensivo, desde finales de septiembre del 2026 hasta los comienzos de diciembre del 2026.
•	Recursos: se utilizarán los recursos humanos, técnicos y económicos disponibles para el equipo de desarrollo.
•	Infraestructura: la disponibilidad del sistema dependerá de la configuración y continuidad de los servicios externos utilizados.
•	Funcionalidad: el producto mínimo viable cubrirá únicamente los procesos definidos como prioritarios.

### Criterios de Aceptación
 El producto mínimo viable será aceptado cuando se demuestre, mediante pruebas documentadas, que:
 
•	Los usuarios pueden iniciar sesión y acceder únicamente a las funciones autorizadas para su rol.
•	Los productos pueden registrarse, consultarse y modificarse correctamente.
•	Los movimientos de inventario quedan registrados para su posterior consulta.
•	Las recepciones, despachos y el alistamiento de los pedidos puedan registrarse cambiando de estado según las reglas definidas.
•	La importación de archivos CSV cargue según lo esperado, informándole al usuario que datos cumplen con la estructura del sistema y cuáles no.
•	Los reportes presentan información consistente con los registros almacenados.
•	Las pruebas funcionales definidas para la versión inicial se ejecuten satisfactoriamente y sus resultados queden documentados.

## Arquitectura
Título: Arquitectura V1 Tu3PL.
https://drive.google.com/file/d/1k0acTOhpkqInCYIc4-SC25RsEu2XU-GB/view?usp=sharing

<img width="775" height="1225" alt="image" src="https://github.com/user-attachments/assets/a61c3a1b-df0d-4bb0-b2b4-2469832d1d16" />

La arquitectura por capas previa, es una propuesta de estructuración generada del resultado del desarrollo del entregable final confirmando que los componentes y los servicios utilizados en la misma están implementados dentro del desarrollo a código. Al llevar a código el proyecto no se tuvo en cuenta los principios de resiliencia, disponibilidad y seguridad; siendo los factores principales a tener en cuenta al diseñar arquitecturas, la escalabilidad si es pensada mediante la estructura de datos porque se usa Mongo DB, fraccionando las colecciones en caso de existir una alta demanda mediante los campos característicos correspondientes a cada proceso del aplicativo.
El proyecto en su primera versión o prototipado lógico presenta una arquitectura monolítica, siendo todos los componentes parte de un mismo ecosistema enseñándole al interprete como será el flujo de los datos mientras se interactúa con la plataforma de la gestión logística de terceros; permitiendo con este primer diagrama la comprensión de lo entregado hasta el momento y que se formulen mejoras mediante otros tipos de arquitecturas ahora si teniendo identificando los elementos claves.
En la arquitectura actual como todo trabaja al unisonó, al implementarse se presentarán problemas en la seguridad porque no se usa un servicio de autenticación sólido o de análisis sobre los flujos de datos entrantes hacia las capas de procesamiento de la información; también se presentan problemas en cuanto a la resiliencia en el momento que si llega a fallar un servicio, obligatoriamente toca comprender todo el proyecto para saber dónde se está generando el incidente que a diferencia de las arquitecturas como SOA o Microservicios; se identifica aisladamente el componente afectado.

## Requisitos Funcionales
<img width="1041" height="1350" alt="image" src="https://github.com/user-attachments/assets/72397c28-f5a3-4877-b932-3fc00046bf58" />
<img width="1050" height="1281" alt="image" src="https://github.com/user-attachments/assets/62bb136d-c01f-49a5-8132-b861f384e2a1" />
<img width="1044" height="1281" alt="image" src="https://github.com/user-attachments/assets/b828f9f7-ea74-4d16-965a-10f37a35b79e" />
<img width="1049" height="1315" alt="image" src="https://github.com/user-attachments/assets/d3cd33a1-8713-4b8b-974f-86fa68846419" />
<img width="1041" height="1060" alt="image" src="https://github.com/user-attachments/assets/c5b5e3fe-b79e-4ff6-acb8-69d5fda6fbfc" />
<img width="1034" height="1094" alt="image" src="https://github.com/user-attachments/assets/f945d48d-fb96-49b3-bbeb-3a691157b1fa" />
<img width="1056" height="1094" alt="image" src="https://github.com/user-attachments/assets/50b314b0-bbac-4476-b1a0-ec841fa36e73" />
<img width="1064" height="1094" alt="image" src="https://github.com/user-attachments/assets/89277195-7d6b-4c81-81fa-fcd125238284" />
<img width="1043" height="1126" alt="image" src="https://github.com/user-attachments/assets/28a73447-b174-4c8e-a042-7c08f517a4ea" />
<img width="1056" height="1077" alt="image" src="https://github.com/user-attachments/assets/f674b103-734c-4e89-8863-500f640e864d" />
<img width="1050" height="1077" alt="image" src="https://github.com/user-attachments/assets/93298277-b867-4a2c-84f0-4a60b194246e" />
<img width="1043" height="993" alt="image" src="https://github.com/user-attachments/assets/8b9adc14-f877-42e9-aebb-201772f9fdad" />
<img width="1039" height="1029" alt="image" src="https://github.com/user-attachments/assets/c5c96acf-957c-4893-be64-8dfcab0643ee" />

## Requisitos No Funcionales
<img width="1041" height="1214" alt="image" src="https://github.com/user-attachments/assets/2d748256-1b41-444f-ae95-fc16e90c8233" />
<img width="1047" height="1313" alt="image" src="https://github.com/user-attachments/assets/d3b4b5c2-4ce4-472c-aeac-9e7745b7b6ed" />
<img width="1058" height="1061" alt="image" src="https://github.com/user-attachments/assets/0757e59b-04d9-43b3-b5cf-be2ab7173bbd" />
<img width="1057" height="1026" alt="image" src="https://github.com/user-attachments/assets/0ba2681d-4873-4cbb-8290-64b606d15ccb" />
<img width="1051" height="1199" alt="image" src="https://github.com/user-attachments/assets/1020f911-9dad-4e03-8de7-2aec47771635" />
<img width="1041" height="1060" alt="image" src="https://github.com/user-attachments/assets/f834f64a-b681-473e-accc-920e621449bd" />
<img width="1047" height="1060" alt="image" src="https://github.com/user-attachments/assets/924b1270-0e08-43f8-9f97-b1fbe37c2177" />
<img width="1051" height="1060" alt="image" src="https://github.com/user-attachments/assets/4dff8ce2-7239-47b0-9569-c4eecfaf1024" />
<img width="1044" height="1060" alt="image" src="https://github.com/user-attachments/assets/cbf2a5b3-9c40-4863-8158-171aee22b99c" />
<img width="1040" height="1257" alt="image" src="https://github.com/user-attachments/assets/bdffd17f-b23c-453d-ba54-3aac28392ade" />
<img width="1030" height="1257" alt="image" src="https://github.com/user-attachments/assets/7f0955fe-2b34-4a32-96e1-f787285c7274" />


























