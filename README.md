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

## Requisitos de Uso
### Requisitos de Hardware
-	Procesador Intel Core i5 / Ryzen 5 o versiones superiores.
-	Memoria RAM de 8GB como mínimo, se recomienda tener en el dispositivo de cómputo un almacenamiento de RAM de 16GB.
-	Almacenamiento de 20 GB libres como mínimo.
-	Sistema operativo Windows en sus versiones 10/11, kernel de Linux o macOS.
-	Señal de internet estable para el uso de los servicios externos, como las consultas generadas por Gemini AI.
-	Dispositivo móvil sea Android o IOS para la realización de pruebas en dispositivos móviles.
  
### Requisitos de Software
-	Node.js en su última versión LTS compatible con React Native Expo.
-	Visual Studio Code.
-	Python en su versión 3.11.2, debido a que en sus versiones posteriores se presentan fallas de compatibilidad con la librería Django Rest Framework.
-	Android Studio, opcional si se quiere hacer ensayos del aplicativo mediante el uso del emulador en Android.
-	Mongo Compass en su última versión.
  
## Lenguajes de Programación y Frameworks
### JavaScript
Es un lenguaje de programación ligero, interpretado o compilado justo a tiempo con funciones de primera clase. Mayormente relacionado para la construcción de páginas web, pero en muchos entornos fuera de los navegadores también es usado por sistemas como Node.js, Apache CouchDB y Adobe Acrobat (Mozilla, s.f).
Las capacidades dinámicas de JavaScript incluyen la construcción de objetos en tiempos de ejecución, listas de parámetros variables, variables de función, creación dinámica de scripts mediante eval, introspección de objetos y la recuperación de código fuente (Mozilla, s.f).

### Python
Python es utilizado ampliamente para aplicaciones web, desarrollo de software, ciencia de datos y machine learning. Preferido por los desarrolladores porque es eficiente y de fácil curva de aprendizaje, además se puede ejecutar en muchas plataformas diferentes. Teniendo una accesibilidad gratuita que se integra bien a todos los tipos de sistemas aumentando la velocidad en el desarrollo (aws, s.f).
Este lenguaje de programación permite que los desarrolladores sean más productivos escribiendo menos líneas de código a comparación de otros lenguajes, contando con una gran biblioteca estándar que contiene códigos reutilizables casi para cualquier tarea.

### React Native
Creado por Facebook y publicado en febrero de 2015, React Native es un framework para la creación de aplicaciones nativas para iOS y Android. Usando el lenguaje de programación JavaScript en lugar de usar Swift o Kotlin, entre otros lenguajes; siendo usado comúnmente para la creación de interfaces de usuario (codigofacilito, s.f).
Un proyecto React Native puede contener código nativo en combinación con codificación JavaScript, dando a entender que al desarrollar un proyecto en JavaScript su compilación en dispositivo móvil podría ser en código JAVA; React Native tiene componentes como JavaScriptCore permitiendo ejecutar el código desarrollado en JavaScript por el navegador Safari perteneciente a Apple y React Native Bridge que es un puente encargado de comunicar el código desde la maquina virtual de JavaScript con el código nativo e incluyendo las APIs nativas de la plataforma en las que se ejecuta la aplicación (codigofacilito, s.f).

### Django
Es el framework web “todo incluido” del ecosistema Python, pensado para levantar aplicaciones robustas y escalables en poco tiempo. Su estructura MVT y sus funciones integradas evitan la dependencia de librería externas, aunque restan flexibilidad y rendimiento. Conveniente para proyectos grandes; para webs simples o en tiempo real (Fontela, 2024).
Django implementa de forma nativa un sistema de administración automático, funcionalidades en la autenticación y los permisos, protección contra vulnerabilidades comunes con otras herramientas más permitiendo añadir funcionalidades rápidamente a cualquier aplicación creada con Python y Django (Fontela, 2024).

## Estructura de Datos
La propuesta sobre la realización de una plataforma para la centralización de los procesos logísticos de terceros con relación a la distribución de los medicamentos hacia los dispensarios finales, se ideo en el curso de bases de datos avanzadas empezando con la construcción de una estructura de datos NoSQL que permita la ejecución en producción de los procesos logísticos de forma ágil y disponible, mediante el fraccionamiento de las colecciones en un escalando horizontal establecido por el gestor de bases de datos o por el propio aplicativo teniendo en cuenta los rangos de fechas de la realización de los registros, los números de remisión en el caso de las recepciones y los despachos, las entradas y las salidas de los movimientos de las mercancías, entre otras combinaciones; se representa la estructura de escalamiento de datos desde el siguiente diagrama.

<img width="975" height="302" alt="image" src="https://github.com/user-attachments/assets/2dcee444-2cbe-4fa0-a099-6e7fb2064ef1" />

### MongoDB
Es un sistema de gestión de bases de datos (DBMS) no relacional de código abierto que emplea documentos flexibles en lugar de tablas y filas, para el procesamiento con el almacenamiento de diversos formatos de datos (IBM, s.f).
Mongo no requiere un sistema de administración de bases de datos relacional (RDBMS), por lo que proporciona un modelo de almacenamiento de datos elástico que permite a los usuarios almacenar y consultar tipos de datos multivariados con facilidad, no solo simplificando la administración de las bases de datos para los desarrolladores sino también crea un entorno altamente escalable para las aplicaciones y los servicios multiplataforma (IBM, s.f).

## Instalación
## Base de Datos
Instalado Mongo Compass, se crea una nueva conexión básica como se ve en la imagen llamada “logística” donde albergará la base de datos conectada para el funcionamiento de la plataforma de la gestión logística tercerizada.

<img width="1034" height="548" alt="image" src="https://github.com/user-attachments/assets/ffb137ba-33b0-4fc4-8c20-2f59c8bfd5ac" />

Siempre al hacer uso de una base de datos su conexión perteneciente debe estar activa, al dar guardar en la configuración anterior se activa la conexión por si sola, pero si se vuelve a usar la base de datos, en el desplegable de la barra lateral se selecciona junto al título de la conexión la opción de “CONNECT” para que las bases de datos almacenadas en la conexión estén operativas.

<img width="1035" height="547" alt="image" src="https://github.com/user-attachments/assets/af831fd3-b62f-41b1-83e6-dca05820dc51" />

Si se usara el proyecto sin tener datos previamente almacenados, en el gestor de base de datos solo se deja la conexión para que al momento de realizar el primer registro se genera la base de datos por si sola, sino como se va a revisar la funcionalidad del proyecto con base al alcance planteado en la actividad dos se crea una base de datos llamada “bodega” junto con el documento “usuario”.

<img width="1035" height="547" alt="image" src="https://github.com/user-attachments/assets/32cfebc0-bf7d-4d03-8b49-83838d0c9ad1" />
<img width="1035" height="547" alt="image" src="https://github.com/user-attachments/assets/1b836c5d-1e90-4966-ab17-8ad029dbce1b" />

En el repositorio de GitHub se encontrará una carpeta llamada “Información BD” conteniendo la información exportada de la base de datos trabajada en el desarrollo del entregable, por lo tanto, el proceso de importación ya teniendo la base de datos “bodega” con la primera colección llamada “usuario”, nos paramos sobre ella y en la barra de navegación en el apartado de “Collection” se selecciona la opción “Importar Data”.

<img width="1035" height="547" alt="image" src="https://github.com/user-attachments/assets/32d18a62-7925-4568-ae3c-87ae534c1e74" />

Desplegándose el explorador de archivos elegimos en la carpeta “Información BD” la base de datos correspondiente a la colección, no siendo confundida con los archivos con extensión .csv que son para importar los registros en masa dentro de la plataforma, para más claridad cada archivo requerido para la importación de las colecciones tendrán nombres como por ejemplo “bodega.usuario.csv”.

<img width="1035" height="547" alt="image" src="https://github.com/user-attachments/assets/33f4f32e-82b4-4b4c-b511-0992565267e5" />

Seleccionando el archivo aparecerá la configuración de la importación sobre la colección, con la posibilidad de cambiar los tipos de campos o ignorar si hay registros vacíos recomendando solo seleccionar la opción de importar sin alterar la configuración por defecto.

Haciendo pruebas usando los endpoints de la API Django mediante las herramientas de prueba y depuración o usando las interfaces de usuario, si llega a fallar la conexión con la base de datos debido a que los tipos de campos establecidos en la importación no son compatibles con las que maneja el proyecto Back End, se realizaría una nueva importación estableciendo los tipos de campos como son manejados en el archivo Serializers.py de Django.

Por lo general se usan los tipos de campo string, float, int, date time, boolean y object id; como su nombre lo indica este último corresponde a los identificadores, por ende, no se modifica en las importaciones.

<img width="1035" height="547" alt="image" src="https://github.com/user-attachments/assets/556234ca-37fd-4358-9ea1-dbe6286046ac" />

Al seleccionar en la opción “Import”, ya quedarían los registros almacenados en la colección correspondiente donde Mongo notifica que el proceso se realizó con éxito indicando cuantos registros se importaron. 

Por cada colección se cuentan con diez registros a excepción de la colección “usuario”, porque va anexado el registro correspondiente al administrador del sistema que no cuenta con una vinculación hacia alguna organización registrada; los nombres que deben llevar las colecciones dentro de la base de datos son:

-	alistamiento.
-	conductor.
-	cross_docking.
-	despacho.
-	empresa.
-	inventario.
-	pedido.
-	producto.
-	recepción.
-	usuario (siendo el ejemplo).
-	vinculación.

<img width="1035" height="547" alt="image" src="https://github.com/user-attachments/assets/b280441f-529c-4271-8df7-5ca52ac8815e" />

### Back-End
El Back-End es provisto por un proyecto Django con dos aplicaciones, la primera llamada “api” gestionando los procedimientos en relación a la lógica de negocio definidos en la base de datos y análisis donde mediante Gemini AI se genera una variedad de gráficos estadísticos incluyendo sus reportes correspondientes gracias a un prompt generado por el usuario; ambos aplicativos se comunican por la librería Django Rest Framework.

Empezamos trabajando con el proyecto Django, accediendo a la carpeta contenedora desde el explorador de Windows y por el cmd se ejecuta el comando “code .” abriendo automáticamente el editor de código Visual Studio Code.

<img width="1035" height="251" alt="image" src="https://github.com/user-attachments/assets/acd6f8ec-03e9-4ba1-8c58-301756001d21" />
<img width="1035" height="307" alt="image" src="https://github.com/user-attachments/assets/860b88b3-a45a-4efc-b5fb-70dfdf864520" />

El proyecto Django viene cargado con un archivo “requirements” conteniendo las librerías utilizadas con su respectivo versionado. Para realizar la instalación de las librerías se debe crear y activar el entorno virtual con los comandos.

python311 -m venv venv
.\venv\scripts\activate

Con relación a la versión de Python, se debe actualizar dentro del entorno virtual el gestor de paquetes “pip” a su última versión.

python311 -m pip install --upgrade pip

Teniendo entorno virtual listo, se procede a la instalación de las librerías usadas con el comando.

pip install -r requirements.txt

Al finalizar la instalación del archivo “requeriments.txt “, se debe configurar el archivo “.env” de la manera como se indica en la siguiente imagen. Dentro del proyecto remoto se encuentra el archivo “.env.example” sin la configuración a enseñar porque debido a las políticas de GitHub al tener el api key correspondiente a los servicios de Gemini AI, no fue permitido realizar el almacenamiento del proyecto completo y de parte nuestra no hay inconveniente en compartir dicha llave; por ello en la ilustración se comparte la forma en que se debe configurar el archivo.

<img width="1035" height="413" alt="image" src="https://github.com/user-attachments/assets/badc7ff5-edd0-4c72-a5d5-8898eca1bd4d" />

Con todo ya preparado nada mas es ejecutar el comando “runserver” correspondiente a Django.

python manage.py runserver

Mediante una de las herramientas de prueba y depuración de APIs en este caso Thunder Client, ya se puede manipular la información de la base de datos desde el back end ejecutado gracias a los endpoints definidos; utilizando los métodos http como POST, GET, PUT y DELETE.

<img width="1035" height="547" alt="image" src="https://github.com/user-attachments/assets/2b78e572-dd60-49b0-b773-84cff0e36572" />
<img width="1034" height="495" alt="image" src="https://github.com/user-attachments/assets/858e7c51-8f85-4ea2-bd7c-c4914abd9be5" />

Al evidenciar en la utilización del método GET direccionando la consulta hacia las recepciones, las relaciones entre los procesos logísticos se almacenan tipo como los muñecos rusos donde la figura mayor contiene a otras de menor tamaño hasta llegar a la más pequeña, esto es logrado porque en el body json correspondiente al nuevo registro de la recepción se agrega en el campo relacionado el id generado por Mongo del registro a vincular, el mismo proceso se realiza con todas las colecciones que contengan al menos una relación.

<img width="1035" height="547" alt="image" src="https://github.com/user-attachments/assets/735907bf-06c0-4fd2-9778-92d531fd3a9b" />

Relacionado a lo anterior se comparte un archivo en GitHub llamado “Datos API.json” con los cuerpos correspondientes a cada colección, de paso sirve como migración hacia las bases de datos si no se desea realizar el proceso desde Mongo Compass.  

En la generación de los gráficos con la información referente a la lógica de negocio, solo se requiere armar un body json con la clave “Prompt” siendo su valor el requerimiento del balance correspondiente al endpoint donde se ejecutará por el método http “POST”; en caso si hace una petición diferente no se generará una respuesta de parte del agente.

<img width="1035" height="547" alt="image" src="https://github.com/user-attachments/assets/2672f61d-7035-475b-b0e7-5d4dd42e31d6" />

#### Endpoints Relacionados a la Lógica de Negocio.
-	Usuarios.
http://127.0.0.1:8000/api/usuarios/
-	Empresas.
http://127.0.0.1:8000/api/empresas/
-	Vinculaciones.
http://127.0.0.1:8000/api/vinculaciones/
-	Productos.
http://127.0.0.1:8000/api/productos/
-	Pedidos.
http://127.0.0.1:8000/api/pedidos/
-	Conductores.
http://127.0.0.1:8000/api/conductores/
-	Recepciones.
http://127.0.0.1:8000/api/recepciones/
-	Inventarios.
http://127.0.0.1:8000/api/inventarios/
-	Cross Dockings.
http://127.0.0.1:8000/api/dockings/
-	Alistamientos.
http://127.0.0.1:8000/api/alistamientos/
-	Despachos.
http://127.0.0.1:8000/api/despachos/

#### Endpoints Relacionados a la Generación de Gráficos.
-	Productos.
http://127.0.0.1:8000/analisis/generate/productos/
-	Pedidos.
http://127.0.0.1:8000/analisis/generate/pedidos/
-	Recepciones.
http://127.0.0.1:8000/analisis/generate/recepciones/
-	Inventarios.
http://127.0.0.1:8000/analisis/generate/inventarios/
-	Cross Dockings.
http://127.0.0.1:8000/analisis/generate/dockings/
-	Alistamientos.
http://127.0.0.1:8000/analisis/generate/alistamientos/
-	Despachos.
http://127.0.0.1:8000/analisis/generate/despachos/

### Front End
Al igual que en el proyecto Back End de Django, se accede al directorio que aloja las interfaces graficas del proyecto con relación al prototipo de la actividad cuatro; el proyecto ejecutable tiene el nombre de “logistica3pl” donde se procede a abrir su estructura en el editor de código de Visual Studio Code.

<img width="1035" height="547" alt="image" src="https://github.com/user-attachments/assets/0e0d86ee-475d-4625-974d-4f2372eb1958" />
<img width="1035" height="276" alt="image" src="https://github.com/user-attachments/assets/79a0efd9-7188-4acd-bc5b-a2b6c2c0c6b1" />
<img width="1035" height="547" alt="image" src="https://github.com/user-attachments/assets/d434f513-718b-49e5-8199-b527bbc6f785" />

Para la instalación de las dependencias solo se necesita el siguiente comando.

npm install

Donde gracias al archivo package.json, se encuentran las librerías utilizadas para lograr el prototipado grafico generando que node.js realice su lectura instalando cada dependencia hacia la carpeta node_modules; simplificando el proceso en vez de realizarlo de forma manual, ya que como desarrolladores no tenemos en cuenta la totalidad de las librerías utilizadas también conociendo que en la creación del proyecto React Native; se instalan librerías por defecto.

Finalizando la instalación de las dependencias, se realiza la ejecución del proyecto con el comando.

npx expo start --web

## Funcionalidad
### Usuarios de Prueba
#### Administrador.
Correo Electrónico: williamadmin@example.com
Contraseña: WilliamAdmin123*

#### Representante.
Correo Electrónico: carlos.gomez@example.com
Contraseña: Prueba123*
Usuario.
Correo Electrónico: valentina.perez@example.com
Contraseña: Valentina789*

### Link del Video Explicativo
Funcionalidad Entrega Final-20261206_164656-Grabación de la reunión.mp4

<img width="1035" height="547" alt="image" src="https://github.com/user-attachments/assets/c61bad58-3c7e-47e3-8f9d-ed85a48594c6" />
<img width="1035" height="547" alt="image" src="https://github.com/user-attachments/assets/3a66c3cd-48d0-4209-b5b0-ab0de9b963fd" />
<img width="1034" height="515" alt="image" src="https://github.com/user-attachments/assets/c0c277dc-b3ab-437c-9c40-3539103477c6" />

## Necesidades Futuras
Para este primer entregable en contraste con la definición del alcance hecho desde la actividad dos, quedaron faltando los procesos de registro y edición hacia la totalidad de las conexiones con la configuración estructurada de las sesiones de usuario, porque actualmente la plataforma autentica, asigna la sesión dependiendo el rol y cierra la sesión en un formato básico demostrativo ajustándose al prototipado de la actividad cuatro, requiriendo utilizar un servicio de API Gateway como mínimo que permita una autenticación con la supervisión hacia las peticiones más segura.  Actualmente cuando la sesión se encuentra abierta, al recargar la página no se mantiene la autenticación; generando un conflicto hacia los componentes divididos dependiendo el rol del usuario identificado.

Estamos hablando de disponibilidad en el alcance, sin contar con el uso de servicios externos donde en el entregable final solo se usó Gemini AI para generar la información estadística enfocada hacia los procesos logísticos concretos; la generación de los balances exportables en PDF se realiza desde el propio React con los resultados arrojados por la respuesta generada desde el modelo de inteligencia artificial, pero al ser un producto de software donde todos sus componentes dependen de otros se necesitaría una ingeniería inversa del mismo, ajustando los componentes ya implementados solventando las carencias que tiene la primera versión a vigente y se modele con base a los principios que debe regir una arquitectura de software de producción, resultando que a el producto de gestión logística se le pueda someter a altos flujos de trabajo.

La estructura actual si podría ser un producto de software de provecho porque los tiempos de respuesta a los que se ha sometido y visto mediante el video han sido agiles, pero si se necesitaría que sea un aplicativo resiliente a fallos con una manutención donde la comprensión de las fallas no requiera un tiempo prolongado en su análisis.


















































