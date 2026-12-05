
import uuid
from collections import Counter

from .ai_provider import GeminiProvider


class ChartDataServiceProductos:

    ALLOWED_FIELDS = {
        "nombre",
        "categoria",
        "descripcion",
        "presentacion",
        "rsanitario",
        "usuario",
    }

    def __init__(self, producto_collection):
        self.collection = producto_collection

    def obtener_productos(self):

        projection = {
            "_id": 1,
            "nombre": 1,
            "categoria": 1,
            "descripcion": 1,
            "presentacion": 1,
            "rsanitario": 1,
            "usuario": 1,
            "data": 1,
        }

        return list(
            self.collection.find({}, projection)
        )

    def descubrir_dimensiones(self, productos):

        dimensiones = {}

        for producto in productos:

            for campo in self.ALLOWED_FIELDS:

                valor = producto.get(campo)

                if isinstance(valor, str) and valor.strip():

                    dimensiones.setdefault(
                        campo, set()
                    ).add(valor.strip())

            data = producto.get("data", {})

            if isinstance(data, dict):

                for campo, valor in data.items():

                    if (
                        isinstance(campo, str)
                        and campo
                        and not campo.startswith("_")
                        and isinstance(valor, str)
                        and valor.strip()
                    ):

                        dimensiones.setdefault(
                            f"data.{campo}", set()
                        ).add(valor.strip())

        return {
            campo: sorted(valores)
            for campo, valores in dimensiones.items()
        }

    def obtener_catalogo(self, productos):

        dimensiones = self.descubrir_dimensiones(productos)

        return [
            {
                "field": campo,
                "unique_values": len(valores),
                "examples": valores[:10],
            }
            for campo, valores in dimensiones.items()
        ]

    def generar_resumen(self, productos):

        dimensiones = self.descubrir_dimensiones(productos)

        return {
            "total_productos": len(productos),
            "dimensiones": {
                campo: {
                    "valores_unicos": len(valores),
                    "valores": valores[:100],
                }
                for campo, valores in dimensiones.items()
            },
        }

    def agrupar_productos(
        self,
        productos,
        dimension,
        metrica="count"
    ):

        dimensiones = self.descubrir_dimensiones(productos)

        if dimension not in dimensiones:
            raise ValueError("Dimensión no disponible")

        if metrica != "count":
            raise ValueError("Métrica no permitida")

        contador = Counter()

        for producto in productos:

            if dimension.startswith("data."):

                campo = dimension.split(".", 1)[1]

                valor = producto.get(
                    "data", {}
                ).get(campo)

            else:

                valor = producto.get(dimension)

            if isinstance(valor, str) and valor.strip():
                contador[valor.strip()] += 1

        return [
            {
                "label": nombre,
                "value": cantidad,
            }
            for nombre, cantidad in contador.most_common()
        ]

    def obtener_datos_graficos(
        self,
        productos,
        instrucciones
    ):

        graficos = []

        for instruccion in instrucciones:

            datos = self.agrupar_productos(
                productos,
                instruccion["dimension"],
                instruccion["metric"],
            )

            graficos.append({
                "id": instruccion["id"],
                "title": instruccion["title"],
                "description": instruccion["description"],
                "type": instruccion["type"],
                "xKey": "label",
                "series": [
                    {
                        "dataKey": "value",
                        "label": "Cantidad de productos",
                    }
                ],
                "data": datos,
            })

        return {
            "total_productos": len(productos),
            "charts": graficos,
        }


class ChartServiceProductos:

    ALLOWED_TYPES = {
        "pie",
        "donut",
        "bar",
        "horizontal_bar",
        "line",
        "stacked_bar",
        "area",
        "scatter",
    }

    MAX_CHARTS = 8

    def __init__(self, producto_collection, provider=None):

        self.data_service = ChartDataServiceProductos(
            producto_collection
        )

        self.provider = provider or GeminiProvider()

    def validar_plan(self, plan, dimensiones):

        if not isinstance(plan, dict):
            raise ValueError("Plan de gráficos inválido")

        charts = plan.get("charts")

        if not isinstance(charts, list):
            raise ValueError("La lista de gráficos es inválida")

        if len(charts) > self.MAX_CHARTS:
            raise ValueError("Se excedió el máximo de gráficos")

        dimensiones_validas = {
            item["field"]
            for item in dimensiones
        }

        instrucciones = []

        for chart in charts:

            if not isinstance(chart, dict):
                raise ValueError("Configuración de gráfico inválida")

            chart_type = chart.get("type")
            dimension = chart.get("dimension")
            metric = chart.get("metric")

            title = chart.get("title")
            description = chart.get("description")

            if chart_type not in self.ALLOWED_TYPES:
                raise ValueError("Tipo de gráfico no permitido")

            if dimension not in dimensiones_validas:
                raise ValueError(
                    f"Dimensión no disponible: {dimension}"
                )

            if metric != "count":
                raise ValueError("Métrica no permitida")

            if not isinstance(title, str) or not title.strip():
                raise ValueError("Título de gráfico inválido")

            if not isinstance(description, str):
                raise ValueError("Descripción inválida")

            instrucciones.append({
                "id": str(uuid.uuid4()),
                "title": title.strip()[:100],
                "description": description.strip()[:250],
                "type": chart_type,
                "dimension": dimension,
                "metric": metric,
            })

        explanation = plan.get("explanation", "")

        if not isinstance(explanation, str):
            explanation = ""

        return {
            "explanation": explanation[:1000],
            "charts": instrucciones,
        }

    def generar_graficos(self, prompt):

        if not isinstance(prompt, str):
            raise ValueError("El prompt debe ser un texto")

        prompt = prompt.strip()

        if not prompt:
            raise ValueError("Debes escribir una solicitud")

        if len(prompt) > 2000:
            raise ValueError("El prompt supera los 2000 caracteres")

        # 1. Obtener productos una sola vez
        productos = self.data_service.obtener_productos()

        if not productos:
            return {
                "explanation": "No existen productos para analizar.",
                "total_productos": 0,
                "charts": [],
            }

        # 2. Descubrir dimensiones
        dimensiones = self.data_service.obtener_catalogo(
            productos
        )

        # 3. Solicitar el plan a Gemini
        plan = self.provider.generate_chart_plan(
            prompt=prompt,
            context={
                "total_productos": len(productos),
                "dimensiones": dimensiones,
            }
        )

        # 4. Validar las instrucciones
        plan_validado = self.validar_plan(
            plan,
            dimensiones
        )

        # 5. Generar gráficos con datos reales
        resultado = self.data_service.obtener_datos_graficos(
            productos,
            plan_validado["charts"]
        )

        # 6. Devolver resultado
        return {
            "explanation": plan_validado["explanation"],
            "total_productos": resultado["total_productos"],
            "charts": resultado["charts"],
        }


class ChartDataServicePedidos:

    ALLOWED_FIELDS = {
        "numero",
        "lote",
        "fCreacion",
        "fRequerimiento",
        "cantidad",
        "pUnidad",
        "pTotal",
        "iva",
        "producto",
        "usuario",
    }

    def __init__(self, pedido_collection):
        self.collection = pedido_collection

    def obtener_pedidos(self):

        projection = {
            "_id": 1,
            "numero": 1,
            "lote": 1,
            "fCreacion": 1,
            "fRequerimiento": 1,
            "cantidad": 1,
            "pUnidad": 1,
            "pTotal": 1,
            "iva": 1,
            "producto": 1,
            "usuario": 1,
            "data": 1,
        }

        return list(
            self.collection.find({}, projection)
        )

    def descubrir_dimensiones(self, pedidos):

        dimensiones = {}

        for pedido in pedidos:

            for campo in self.ALLOWED_FIELDS:

                valor = pedido.get(campo)

                if isinstance(valor, str) and valor.strip():

                    dimensiones.setdefault(
                        campo, set()
                    ).add(valor.strip())

            data = pedido.get("data", {})

            if isinstance(data, dict):

                for campo, valor in data.items():

                    if (
                        isinstance(campo, str)
                        and campo
                        and not campo.startswith("_")
                        and isinstance(valor, str)
                        and valor.strip()
                    ):

                        dimensiones.setdefault(
                            f"data.{campo}", set()
                        ).add(valor.strip())

        return {
            campo: sorted(valores)
            for campo, valores in dimensiones.items()
        }

    def obtener_catalogo(self, pedidos):

        dimensiones = self.descubrir_dimensiones(pedidos)

        return [
            {
                "field": campo,
                "unique_values": len(valores),
                "examples": valores[:10],
            }
            for campo, valores in dimensiones.items()
        ]

    def generar_resumen(self, pedidos):

        dimensiones = self.descubrir_dimensiones(pedidos)

        return {
            "total_pedidos": len(pedidos),
            "dimensiones": {
                campo: {
                    "valores_unicos": len(valores),
                    "valores": valores[:100],
                }
                for campo, valores in dimensiones.items()
            },
        }

    def agrupar_pedidos(
        self,
        pedidos,
        dimension,
        metrica="count"
    ):

        dimensiones = self.descubrir_dimensiones(pedidos)

        if dimension not in dimensiones:
            raise ValueError("Dimensión no disponible")

        if metrica != "count":
            raise ValueError("Métrica no permitida")

        contador = Counter()

        for pedido in pedidos:

            if dimension.startswith("data."):

                campo = dimension.split(".", 1)[1]

                valor = pedido.get(
                    "data", {}
                ).get(campo)

            else:

                valor = pedido.get(dimension)

            if isinstance(valor, str) and valor.strip():
                contador[valor.strip()] += 1

        return [
            {
                "label": lote,
                "value": cantidad,
            }
            for lote, cantidad in contador.most_common()
        ]

    def obtener_datos_graficos(
        self,
        pedidos,
        instrucciones
    ):

        graficos = []

        for instruccion in instrucciones:

            datos = self.agrupar_pedidos(
                pedidos,
                instruccion["dimension"],
                instruccion["metric"],
            )

            graficos.append({
                "id": instruccion["id"],
                "title": instruccion["title"],
                "description": instruccion["description"],
                "type": instruccion["type"],
                "xKey": "label",
                "series": [
                    {
                        "dataKey": "value",
                        "label": "Cantidad de pedidos",
                    }
                ],
                "data": datos,
            })

        return {
            "total_pedidos": len(pedidos),
            "charts": graficos,
        }


class ChartServicePedidos:

    ALLOWED_TYPES = {
        "pie",
        "donut",
        "bar",
        "horizontal_bar",
        "line",
        "stacked_bar",
        "area",
        "scatter",
    }

    MAX_CHARTS = 8

    def __init__(self, pedido_collection, provider=None):

        self.data_service = ChartDataServicePedidos(
            pedido_collection
        )

        self.provider = provider or GeminiProvider()

    def validar_plan(self, plan, dimensiones):

        if not isinstance(plan, dict):
            raise ValueError("Plan de gráficos inválido")

        charts = plan.get("charts")

        if not isinstance(charts, list):
            raise ValueError("La lista de gráficos es inválida")

        if len(charts) > self.MAX_CHARTS:
            raise ValueError("Se excedió el máximo de gráficos")

        dimensiones_validas = {
            item["field"]
            for item in dimensiones
        }

        instrucciones = []

        for chart in charts:

            if not isinstance(chart, dict):
                raise ValueError("Configuración de gráfico inválida")

            chart_type = chart.get("type")
            dimension = chart.get("dimension")
            metric = chart.get("metric")

            title = chart.get("title")
            description = chart.get("description")

            if chart_type not in self.ALLOWED_TYPES:
                raise ValueError("Tipo de gráfico no permitido")

            if dimension not in dimensiones_validas:
                raise ValueError(
                    f"Dimensión no disponible: {dimension}"
                )

            if metric != "count":
                raise ValueError("Métrica no permitida")

            if not isinstance(title, str) or not title.strip():
                raise ValueError("Título de gráfico inválido")

            if not isinstance(description, str):
                raise ValueError("Descripción inválida")

            instrucciones.append({
                "id": str(uuid.uuid4()),
                "title": title.strip()[:100],
                "description": description.strip()[:250],
                "type": chart_type,
                "dimension": dimension,
                "metric": metric,
            })

        explanation = plan.get("explanation", "")

        if not isinstance(explanation, str):
            explanation = ""

        return {
            "explanation": explanation[:1000],
            "charts": instrucciones,
        }

    def generar_graficos(self, prompt):

        if not isinstance(prompt, str):
            raise ValueError("El prompt debe ser un texto")

        prompt = prompt.strip()

        if not prompt:
            raise ValueError("Debes escribir una solicitud")

        if len(prompt) > 2000:
            raise ValueError("El prompt supera los 2000 caracteres")

        # 1. Obtener pedidos una sola vez
        pedidos = self.data_service.obtener_pedidos()

        if not pedidos:
            return {
                "explanation": "No existen pedidos para analizar.",
                "total_pedidos": 0,
                "charts": [],
            }

        # 2. Descubrir dimensiones
        dimensiones = self.data_service.obtener_catalogo(
            pedidos
        )

        # 3. Solicitar el plan a Gemini
        plan = self.provider.generate_chart_plan(
            prompt=prompt,
            context={
                "total_pedidos": len(pedidos),
                "dimensiones": dimensiones,
            }
        )

        # 4. Validar las instrucciones
        plan_validado = self.validar_plan(
            plan,
            dimensiones
        )

        # 5. Generar gráficos con datos reales
        resultado = self.data_service.obtener_datos_graficos(
            pedidos,
            plan_validado["charts"]
        )

        # 6. Devolver resultado
        return {
            "explanation": plan_validado["explanation"],
            "total_pedidos": resultado["total_pedidos"],
            "charts": resultado["charts"],
        }


class ChartDataServiceRecepciones:

    ALLOWED_FIELDS = {
        "remision",
        "fRecogida",
        "hRecogida",
        "vEstimado",
        "fLlegada",
        "hLlegada",
        "lote",
        "fFabricacion",
        "fVencimiento",
        "cantidad",
        "pUnidad",
        "pTotal",
        "iva",
        "producto",
        "conductor",
        "usuario",
    }

    def __init__(self, recepcion_collection):
        self.collection = recepcion_collection

    def obtener_recepciones(self):

        projection = {
            "_id": 1,
            "remision": 1,
            "fRecogida": 1,
            "hRecogida": 1,
            "vEstimado": 1,
            "fLlegada": 1,
            "hLlegada": 1,
            "lote": 1,
            "fFabricacion": 1,
            "fVencimiento": 1,
            "cantidad": 1,
            "pUnidad": 1,
            "pTotal": 1,
            "iva": 1,
            "producto": 1,
            "conductor": 1,
            "usuario": 1,
            "data": 1,
        }

        return list(
            self.collection.find({}, projection)
        )

    def descubrir_dimensiones(self, recepciones):

        dimensiones = {}

        for recepcion in recepciones:

            for campo in self.ALLOWED_FIELDS:

                valor = recepcion.get(campo)

                if isinstance(valor, str) and valor.strip():

                    dimensiones.setdefault(
                        campo, set()
                    ).add(valor.strip())

            data = recepcion.get("data", {})

            if isinstance(data, dict):

                for campo, valor in data.items():

                    if (
                        isinstance(campo, str)
                        and campo
                        and not campo.startswith("_")
                        and isinstance(valor, str)
                        and valor.strip()
                    ):

                        dimensiones.setdefault(
                            f"data.{campo}", set()
                        ).add(valor.strip())

        return {
            campo: sorted(valores)
            for campo, valores in dimensiones.items()
        }

    def obtener_catalogo(self, recepciones):

        dimensiones = self.descubrir_dimensiones(recepciones)

        return [
            {
                "field": campo,
                "unique_values": len(valores),
                "examples": valores[:10],
            }
            for campo, valores in dimensiones.items()
        ]

    def generar_resumen(self, recepciones):

        dimensiones = self.descubrir_dimensiones(recepciones)

        return {
            "total_recepciones": len(recepciones),
            "dimensiones": {
                campo: {
                    "valores_unicos": len(valores),
                    "valores": valores[:100],
                }
                for campo, valores in dimensiones.items()
            },
        }

    def agrupar_recepciones(
        self,
        recepciones,
        dimension,
        metrica="count"
    ):

        dimensiones = self.descubrir_dimensiones(recepciones)

        if dimension not in dimensiones:
            raise ValueError("Dimensión no disponible")

        if metrica != "count":
            raise ValueError("Métrica no permitida")

        contador = Counter()

        for recepcion in recepciones:

            if dimension.startswith("data."):

                campo = dimension.split(".", 1)[1]

                valor = recepcion.get(
                    "data", {}
                ).get(campo)

            else:

                valor = recepcion.get(dimension)

            if isinstance(valor, str) and valor.strip():
                contador[valor.strip()] += 1

        return [
            {
                "label": remision,
                "value": cantidad,
            }
            for remision, cantidad in contador.most_common()
        ]

    def obtener_datos_graficos(
        self,
        recepciones,
        instrucciones
    ):

        graficos = []

        for instruccion in instrucciones:

            datos = self.agrupar_recepciones(
                recepciones,
                instruccion["dimension"],
                instruccion["metric"],
            )

            graficos.append({
                "id": instruccion["id"],
                "title": instruccion["title"],
                "description": instruccion["description"],
                "type": instruccion["type"],
                "xKey": "label",
                "series": [
                    {
                        "dataKey": "value",
                        "label": "Cantidad de recepciones",
                    }
                ],
                "data": datos,
            })

        return {
            "total_recepciones": len(recepciones),
            "charts": graficos,
        }


class ChartServiceRecepciones:

    ALLOWED_TYPES = {
        "pie",
        "donut",
        "bar",
        "horizontal_bar",
        "line",
        "stacked_bar",
        "area",
        "scatter",
    }

    MAX_CHARTS = 8

    def __init__(self, recepcion_collection, provider=None):

        self.data_service = ChartDataServiceRecepciones(
            recepcion_collection
        )

        self.provider = provider or GeminiProvider()

    def validar_plan(self, plan, dimensiones):

        if not isinstance(plan, dict):
            raise ValueError("Plan de gráficos inválido")

        charts = plan.get("charts")

        if not isinstance(charts, list):
            raise ValueError("La lista de gráficos es inválida")

        if len(charts) > self.MAX_CHARTS:
            raise ValueError("Se excedió el máximo de gráficos")

        dimensiones_validas = {
            item["field"]
            for item in dimensiones
        }

        instrucciones = []

        for chart in charts:

            if not isinstance(chart, dict):
                raise ValueError("Configuración de gráfico inválida")

            chart_type = chart.get("type")
            dimension = chart.get("dimension")
            metric = chart.get("metric")

            title = chart.get("title")
            description = chart.get("description")

            if chart_type not in self.ALLOWED_TYPES:
                raise ValueError("Tipo de gráfico no permitido")

            if dimension not in dimensiones_validas:
                raise ValueError(
                    f"Dimensión no disponible: {dimension}"
                )

            if metric != "count":
                raise ValueError("Métrica no permitida")

            if not isinstance(title, str) or not title.strip():
                raise ValueError("Título de gráfico inválido")

            if not isinstance(description, str):
                raise ValueError("Descripción inválida")

            instrucciones.append({
                "id": str(uuid.uuid4()),
                "title": title.strip()[:100],
                "description": description.strip()[:250],
                "type": chart_type,
                "dimension": dimension,
                "metric": metric,
            })

        explanation = plan.get("explanation", "")

        if not isinstance(explanation, str):
            explanation = ""

        return {
            "explanation": explanation[:1000],
            "charts": instrucciones,
        }

    def generar_graficos(self, prompt):

        if not isinstance(prompt, str):
            raise ValueError("El prompt debe ser un texto")

        prompt = prompt.strip()

        if not prompt:
            raise ValueError("Debes escribir una solicitud")

        if len(prompt) > 2000:
            raise ValueError("El prompt supera los 2000 caracteres")

        # 1. Obtener recepciones una sola vez
        recepciones = self.data_service.obtener_recepciones()

        if not recepciones:
            return {
                "explanation": "No existen recepciones para analizar.",
                "total_recepciones": 0,
                "charts": [],
            }

        # 2. Descubrir dimensiones
        dimensiones = self.data_service.obtener_catalogo(
            recepciones
        )

        # 3. Solicitar el plan a Gemini
        plan = self.provider.generate_chart_plan(
            prompt=prompt,
            context={
                "total_recepciones": len(recepciones),
                "dimensiones": dimensiones,
            }
        )

        # 4. Validar las instrucciones
        plan_validado = self.validar_plan(
            plan,
            dimensiones
        )

        # 5. Generar gráficos con datos reales
        resultado = self.data_service.obtener_datos_graficos(
            recepciones,
            plan_validado["charts"]
        )

        # 6. Devolver resultado
        return {
            "explanation": plan_validado["explanation"],
            "total_recepciones": resultado["total_recepciones"],
            "charts": resultado["charts"],
        }


class ChartDataServiceInventarios:

    ALLOWED_FIELDS = {
        "fecha",
        "tMovimiento",
        "cantidad",
        "stock",
        "producto",
        "recepcion",
        "usuario",
    }

    def __init__(self, inventario_collection):
        self.collection = inventario_collection

    def obtener_inventarios(self):

        projection = {
            "_id": 1,
            "fecha": 1,
            "tMovimiento": 1,
            "cantidad": 1,
            "stock": 1,
            "producto": 1,
            "recepcion": 1,
            "usuario": 1,
            "data": 1,
        }

        return list(
            self.collection.find({}, projection)
        )

    def descubrir_dimensiones(self, inventarios):

        dimensiones = {}

        for inventario in inventarios:

            for campo in self.ALLOWED_FIELDS:

                valor = inventario.get(campo)

                if isinstance(valor, str) and valor.strip():

                    dimensiones.setdefault(
                        campo, set()
                    ).add(valor.strip())

            data = inventario.get("data", {})

            if isinstance(data, dict):

                for campo, valor in data.items():

                    if (
                        isinstance(campo, str)
                        and campo
                        and not campo.startswith("_")
                        and isinstance(valor, str)
                        and valor.strip()
                    ):

                        dimensiones.setdefault(
                            f"data.{campo}", set()
                        ).add(valor.strip())

        return {
            campo: sorted(valores)
            for campo, valores in dimensiones.items()
        }

    def obtener_catalogo(self, inventarios):

        dimensiones = self.descubrir_dimensiones(inventarios)

        return [
            {
                "field": campo,
                "unique_values": len(valores),
                "examples": valores[:10],
            }
            for campo, valores in dimensiones.items()
        ]

    def generar_resumen(self, inventarios):

        dimensiones = self.descubrir_dimensiones(inventarios)

        return {
            "total_inventarios": len(inventarios),
            "dimensiones": {
                campo: {
                    "valores_unicos": len(valores),
                    "valores": valores[:100],
                }
                for campo, valores in dimensiones.items()
            },
        }

    def agrupar_inventarios(
        self,
        inventarios,
        dimension,
        metrica="count"
    ):

        dimensiones = self.descubrir_dimensiones(inventarios)

        if dimension not in dimensiones:
            raise ValueError("Dimensión no disponible")

        if metrica != "count":
            raise ValueError("Métrica no permitida")

        contador = Counter()

        for inventario in inventarios:

            if dimension.startswith("data."):

                campo = dimension.split(".", 1)[1]

                valor = inventario.get(
                    "data", {}
                ).get(campo)

            else:

                valor = inventario.get(dimension)

            if isinstance(valor, str) and valor.strip():
                contador[valor.strip()] += 1

        return [
            {
                "label": tMovimiento,
                "value": cantidad,
            }
            for tMovimiento, cantidad in contador.most_common()
        ]

    def obtener_datos_graficos(
        self,
        inventarios,
        instrucciones
    ):

        graficos = []

        for instruccion in instrucciones:

            datos = self.agrupar_inventarios(
                inventarios,
                instruccion["dimension"],
                instruccion["metric"],
            )

            graficos.append({
                "id": instruccion["id"],
                "title": instruccion["title"],
                "description": instruccion["description"],
                "type": instruccion["type"],
                "xKey": "label",
                "series": [
                    {
                        "dataKey": "value",
                        "label": "Cantidad de inventarios",
                    }
                ],
                "data": datos,
            })

        return {
            "total_inventarios": len(inventarios),
            "charts": graficos,
        }


class ChartServiceInventarios:

    ALLOWED_TYPES = {
        "pie",
        "donut",
        "bar",
        "horizontal_bar",
        "line",
        "stacked_bar",
        "area",
        "scatter",
    }

    MAX_CHARTS = 8

    def __init__(self, inventario_collection, provider=None):

        self.data_service = ChartDataServiceInventarios(
            inventario_collection
        )

        self.provider = provider or GeminiProvider()

    def validar_plan(self, plan, dimensiones):

        if not isinstance(plan, dict):
            raise ValueError("Plan de gráficos inválido")

        charts = plan.get("charts")

        if not isinstance(charts, list):
            raise ValueError("La lista de gráficos es inválida")

        if len(charts) > self.MAX_CHARTS:
            raise ValueError("Se excedió el máximo de gráficos")

        dimensiones_validas = {
            item["field"]
            for item in dimensiones
        }

        instrucciones = []

        for chart in charts:

            if not isinstance(chart, dict):
                raise ValueError("Configuración de gráfico inválida")

            chart_type = chart.get("type")
            dimension = chart.get("dimension")
            metric = chart.get("metric")

            title = chart.get("title")
            description = chart.get("description")

            if chart_type not in self.ALLOWED_TYPES:
                raise ValueError("Tipo de gráfico no permitido")

            if dimension not in dimensiones_validas:
                raise ValueError(
                    f"Dimensión no disponible: {dimension}"
                )

            if metric != "count":
                raise ValueError("Métrica no permitida")

            if not isinstance(title, str) or not title.strip():
                raise ValueError("Título de gráfico inválido")

            if not isinstance(description, str):
                raise ValueError("Descripción inválida")

            instrucciones.append({
                "id": str(uuid.uuid4()),
                "title": title.strip()[:100],
                "description": description.strip()[:250],
                "type": chart_type,
                "dimension": dimension,
                "metric": metric,
            })

        explanation = plan.get("explanation", "")

        if not isinstance(explanation, str):
            explanation = ""

        return {
            "explanation": explanation[:1000],
            "charts": instrucciones,
        }

    def generar_graficos(self, prompt):

        if not isinstance(prompt, str):
            raise ValueError("El prompt debe ser un texto")

        prompt = prompt.strip()

        if not prompt:
            raise ValueError("Debes escribir una solicitud")

        if len(prompt) > 2000:
            raise ValueError("El prompt supera los 2000 caracteres")

        # 1. Obtener inventarios una sola vez
        inventarios = self.data_service.obtener_inventarios()

        if not inventarios:
            return {
                "explanation": "No existen inventarios para analizar.",
                "total_inventarios": 0,
                "charts": [],
            }

        # 2. Descubrir dimensiones
        dimensiones = self.data_service.obtener_catalogo(
            inventarios
        )

        # 3. Solicitar el plan a Gemini
        plan = self.provider.generate_chart_plan(
            prompt=prompt,
            context={
                "total_inventarios": len(inventarios),
                "dimensiones": dimensiones,
            }
        )

        # 4. Validar las instrucciones
        plan_validado = self.validar_plan(
            plan,
            dimensiones
        )

        # 5. Generar gráficos con datos reales
        resultado = self.data_service.obtener_datos_graficos(
            inventarios,
            plan_validado["charts"]
        )

        # 6. Devolver resultado
        return {
            "explanation": plan_validado["explanation"],
            "total_inventarios": resultado["total_inventarios"],
            "charts": resultado["charts"],
        }


class ChartDataServiceDockings:

    ALLOWED_FIELDS = {
        "numero",
        "fInicio",
        "hInicio",
        "fFin",
        "hFin",
        "tEstancia",
        "estado",
        "aAsignada",
        "producto",
        "pedido",
        "usuario",
    }

    def __init__(self, dockings_collection):
        self.collection = dockings_collection

    def obtener_dockings(self):

        projection = {
            "_id": 1,
            "numero": 1,
            "fInicio": 1,
            "hInicio": 1,
            "fFin": 1,
            "hFin": 1,
            "tEstancia": 1,
            "estado": 1,
            "aAsignada": 1,
            "producto": 1,
            "pedido": 1,
            "usuario": 1,
            "data": 1,
        }

        return list(
            self.collection.find({}, projection)
        )

    def descubrir_dimensiones(self, dockings):

        dimensiones = {}

        for docking in dockings:

            for campo in self.ALLOWED_FIELDS:

                valor = docking.get(campo)

                if isinstance(valor, str) and valor.strip():

                    dimensiones.setdefault(
                        campo, set()
                    ).add(valor.strip())

            data = docking.get("data", {})

            if isinstance(data, dict):

                for campo, valor in data.items():

                    if (
                        isinstance(campo, str)
                        and campo
                        and not campo.startswith("_")
                        and isinstance(valor, str)
                        and valor.strip()
                    ):

                        dimensiones.setdefault(
                            f"data.{campo}", set()
                        ).add(valor.strip())

        return {
            campo: sorted(valores)
            for campo, valores in dimensiones.items()
        }

    def obtener_catalogo(self, dockings):

        dimensiones = self.descubrir_dimensiones(dockings)

        return [
            {
                "field": campo,
                "unique_values": len(valores),
                "examples": valores[:10],
            }
            for campo, valores in dimensiones.items()
        ]

    def generar_resumen(self, dockings):

        dimensiones = self.descubrir_dimensiones(dockings)

        return {
            "total_dockings": len(dockings),
            "dimensiones": {
                campo: {
                    "valores_unicos": len(valores),
                    "valores": valores[:100],
                }
                for campo, valores in dimensiones.items()
            },
        }

    def agrupar_dockings(
        self,
        dockings,
        dimension,
        metrica="count"
    ):

        dimensiones = self.descubrir_dimensiones(dockings)

        if dimension not in dimensiones:
            raise ValueError("Dimensión no disponible")

        if metrica != "count":
            raise ValueError("Métrica no permitida")

        contador = Counter()

        for docking in dockings:

            if dimension.startswith("data."):

                campo = dimension.split(".", 1)[1]

                valor = docking.get(
                    "data", {}
                ).get(campo)

            else:

                valor = docking.get(dimension)

            if isinstance(valor, str) and valor.strip():
                contador[valor.strip()] += 1

        return [
            {
                "label": numero,
                "value": cantidad,
            }
            for numero, cantidad in contador.most_common()
        ]

    def obtener_datos_graficos(
        self,
        dockings,
        instrucciones
    ):

        graficos = []

        for instruccion in instrucciones:

            datos = self.agrupar_dockings(
                dockings,
                instruccion["dimension"],
                instruccion["metric"],
            )

            graficos.append({
                "id": instruccion["id"],
                "title": instruccion["title"],
                "description": instruccion["description"],
                "type": instruccion["type"],
                "xKey": "label",
                "series": [
                    {
                        "dataKey": "value",
                        "label": "Cantidad de dockings",
                    }
                ],
                "data": datos,
            })

        return {
            "total_dockings": len(dockings),
            "charts": graficos,
        }


class ChartServiceDockings:

    ALLOWED_TYPES = {
        "pie",
        "donut",
        "bar",
        "horizontal_bar",
        "line",
        "stacked_bar",
        "area",
        "scatter",
    }

    MAX_CHARTS = 8

    def __init__(self, docking_collection, provider=None):

        self.data_service = ChartDataServiceDockings(
            docking_collection
        )

        self.provider = provider or GeminiProvider()

    def validar_plan(self, plan, dimensiones):

        if not isinstance(plan, dict):
            raise ValueError("Plan de gráficos inválido")

        charts = plan.get("charts")

        if not isinstance(charts, list):
            raise ValueError("La lista de gráficos es inválida")

        if len(charts) > self.MAX_CHARTS:
            raise ValueError("Se excedió el máximo de gráficos")

        dimensiones_validas = {
            item["field"]
            for item in dimensiones
        }

        instrucciones = []

        for chart in charts:

            if not isinstance(chart, dict):
                raise ValueError("Configuración de gráfico inválida")

            chart_type = chart.get("type")
            dimension = chart.get("dimension")
            metric = chart.get("metric")

            title = chart.get("title")
            description = chart.get("description")

            if chart_type not in self.ALLOWED_TYPES:
                raise ValueError("Tipo de gráfico no permitido")

            if dimension not in dimensiones_validas:
                raise ValueError(
                    f"Dimensión no disponible: {dimension}"
                )

            if metric != "count":
                raise ValueError("Métrica no permitida")

            if not isinstance(title, str) or not title.strip():
                raise ValueError("Título de gráfico inválido")

            if not isinstance(description, str):
                raise ValueError("Descripción inválida")

            instrucciones.append({
                "id": str(uuid.uuid4()),
                "title": title.strip()[:100],
                "description": description.strip()[:250],
                "type": chart_type,
                "dimension": dimension,
                "metric": metric,
            })

        explanation = plan.get("explanation", "")

        if not isinstance(explanation, str):
            explanation = ""

        return {
            "explanation": explanation[:1000],
            "charts": instrucciones,
        }

    def generar_graficos(self, prompt):

        if not isinstance(prompt, str):
            raise ValueError("El prompt debe ser un texto")

        prompt = prompt.strip()

        if not prompt:
            raise ValueError("Debes escribir una solicitud")

        if len(prompt) > 2000:
            raise ValueError("El prompt supera los 2000 caracteres")

        # 1. Obtener dockings una sola vez
        dockings = self.data_service.obtener_dockings()

        if not dockings:
            return {
                "explanation": "No existen dockings para analizar.",
                "total_dockings": 0,
                "charts": [],
            }

        # 2. Descubrir dimensiones
        dimensiones = self.data_service.obtener_catalogo(
            dockings
        )

        # 3. Solicitar el plan a Gemini
        plan = self.provider.generate_chart_plan(
            prompt=prompt,
            context={
                "total_dockings": len(dockings),
                "dimensiones": dimensiones,
            }
        )

        # 4. Validar las instrucciones
        plan_validado = self.validar_plan(
            plan,
            dimensiones
        )

        # 5. Generar gráficos con datos reales
        resultado = self.data_service.obtener_datos_graficos(
            dockings,
            plan_validado["charts"]
        )

        # 6. Devolver resultado
        return {
            "explanation": plan_validado["explanation"],
            "total_dockings": resultado["total_dockings"],
            "charts": resultado["charts"],
        }


class ChartDataServiceAlistamientos:

    ALLOWED_FIELDS = {
        "numero",
        "tipo",
        "fInicio",
        "hInicio",
        "fFin",
        "hFin",
        "estado",
        "aAsignada",
        "producto",
        "pedido",
        "usuario",
    }

    def __init__(self, alistamiento_collection):
        self.collection = alistamiento_collection

    def obtener_alistamientos(self):

        projection = {
            "_id": 1,
            "numero": 1,
            "tipo": 1,
            "fInicio": 1,
            "hInicio": 1,
            "fFin": 1,
            "hFin": 1,
            "estado": 1,
            "aAsignada": 1,
            "producto": 1,
            "pedido": 1,
            "usuario": 1,
            "data": 1,
        }

        return list(
            self.collection.find({}, projection)
        )

    def descubrir_dimensiones(self, alistamientos):

        dimensiones = {}

        for alistamiento in alistamientos:

            for campo in self.ALLOWED_FIELDS:

                valor = alistamiento.get(campo)

                if isinstance(valor, str) and valor.strip():

                    dimensiones.setdefault(
                        campo, set()
                    ).add(valor.strip())

            data = alistamiento.get("data", {})

            if isinstance(data, dict):

                for campo, valor in data.items():

                    if (
                        isinstance(campo, str)
                        and campo
                        and not campo.startswith("_")
                        and isinstance(valor, str)
                        and valor.strip()
                    ):

                        dimensiones.setdefault(
                            f"data.{campo}", set()
                        ).add(valor.strip())

        return {
            campo: sorted(valores)
            for campo, valores in dimensiones.items()
        }

    def obtener_catalogo(self, alistamientos):

        dimensiones = self.descubrir_dimensiones(alistamientos)

        return [
            {
                "field": campo,
                "unique_values": len(valores),
                "examples": valores[:10],
            }
            for campo, valores in dimensiones.items()
        ]

    def generar_resumen(self, alistamientos):

        dimensiones = self.descubrir_dimensiones(alistamientos)

        return {
            "total_alistamientos": len(alistamientos),
            "dimensiones": {
                campo: {
                    "valores_unicos": len(valores),
                    "valores": valores[:100],
                }
                for campo, valores in dimensiones.items()
            },
        }

    def agrupar_alistamientos(
        self,
        alistamientos,
        dimension,
        metrica="count"
    ):

        dimensiones = self.descubrir_dimensiones(alistamientos)

        if dimension not in dimensiones:
            raise ValueError("Dimensión no disponible")

        if metrica != "count":
            raise ValueError("Métrica no permitida")

        contador = Counter()

        for alistamiento in alistamientos:

            if dimension.startswith("data."):

                campo = dimension.split(".", 1)[1]

                valor = alistamiento.get(
                    "data", {}
                ).get(campo)

            else:

                valor = alistamiento.get(dimension)

            if isinstance(valor, str) and valor.strip():
                contador[valor.strip()] += 1

        return [
            {
                "label": tipo,
                "value": cantidad,
            }
            for tipo, cantidad in contador.most_common()
        ]

    def obtener_datos_graficos(
        self,
        alistamientos,
        instrucciones
    ):

        graficos = []

        for instruccion in instrucciones:

            datos = self.agrupar_alistamientos(
                alistamientos,
                instruccion["dimension"],
                instruccion["metric"],
            )

            graficos.append({
                "id": instruccion["id"],
                "title": instruccion["title"],
                "description": instruccion["description"],
                "type": instruccion["type"],
                "xKey": "label",
                "series": [
                    {
                        "dataKey": "value",
                        "label": "Cantidad de alistamientos",
                    }
                ],
                "data": datos,
            })

        return {
            "total_alistamientos": len(alistamientos),
            "charts": graficos,
        }


class ChartServiceAlistamientos:

    ALLOWED_TYPES = {
        "pie",
        "donut",
        "bar",
        "horizontal_bar",
        "line",
        "stacked_bar",
        "area",
        "scatter",
    }

    MAX_CHARTS = 8

    def __init__(self, alistamiento_collection, provider=None):

        self.data_service = ChartDataServiceAlistamientos(
            alistamiento_collection
        )

        self.provider = provider or GeminiProvider()

    def validar_plan(self, plan, dimensiones):

        if not isinstance(plan, dict):
            raise ValueError("Plan de gráficos inválido")

        charts = plan.get("charts")

        if not isinstance(charts, list):
            raise ValueError("La lista de gráficos es inválida")

        if len(charts) > self.MAX_CHARTS:
            raise ValueError("Se excedió el máximo de gráficos")

        dimensiones_validas = {
            item["field"]
            for item in dimensiones
        }

        instrucciones = []

        for chart in charts:

            if not isinstance(chart, dict):
                raise ValueError("Configuración de gráfico inválida")

            chart_type = chart.get("type")
            dimension = chart.get("dimension")
            metric = chart.get("metric")

            title = chart.get("title")
            description = chart.get("description")

            if chart_type not in self.ALLOWED_TYPES:
                raise ValueError("Tipo de gráfico no permitido")

            if dimension not in dimensiones_validas:
                raise ValueError(
                    f"Dimensión no disponible: {dimension}"
                )

            if metric != "count":
                raise ValueError("Métrica no permitida")

            if not isinstance(title, str) or not title.strip():
                raise ValueError("Título de gráfico inválido")

            if not isinstance(description, str):
                raise ValueError("Descripción inválida")

            instrucciones.append({
                "id": str(uuid.uuid4()),
                "title": title.strip()[:100],
                "description": description.strip()[:250],
                "type": chart_type,
                "dimension": dimension,
                "metric": metric,
            })

        explanation = plan.get("explanation", "")

        if not isinstance(explanation, str):
            explanation = ""

        return {
            "explanation": explanation[:1000],
            "charts": instrucciones,
        }

    def generar_graficos(self, prompt):

        if not isinstance(prompt, str):
            raise ValueError("El prompt debe ser un texto")

        prompt = prompt.strip()

        if not prompt:
            raise ValueError("Debes escribir una solicitud")

        if len(prompt) > 2000:
            raise ValueError("El prompt supera los 2000 caracteres")

        # 1. Obtener alistamientos una sola vez
        alistamientos = self.data_service.obtener_alistamientos()

        if not alistamientos:
            return {
                "explanation": "No existen alistamientos para analizar.",
                "total_alistamientos": 0,
                "charts": [],
            }

        # 2. Descubrir dimensiones
        dimensiones = self.data_service.obtener_catalogo(
            alistamientos
        )

        # 3. Solicitar el plan a Gemini
        plan = self.provider.generate_chart_plan(
            prompt=prompt,
            context={
                "total_alistamientos": len(alistamientos),
                "dimensiones": dimensiones,
            }
        )

        # 4. Validar las instrucciones
        plan_validado = self.validar_plan(
            plan,
            dimensiones
        )

        # 5. Generar gráficos con datos reales
        resultado = self.data_service.obtener_datos_graficos(
            alistamientos,
            plan_validado["charts"]
        )

        # 6. Devolver resultado
        return {
            "explanation": plan_validado["explanation"],
            "total_alistamientos": resultado["total_alistamientos"],
            "charts": resultado["charts"],
        }


class ChartDataServiceDespachos:

    ALLOWED_FIELDS = {
        "remision",
        "fRecogida",
        "hRecogida",
        "vEstimado",
        "fLlegada",
        "hLlegada",
        "lote",
        "fFabricacion",
        "fVencimiento",
        "producto",
        "conductor",
        "pedido",
        "usuario",
    }

    def __init__(self, despacho_collection):
        self.collection = despacho_collection

    def obtener_despachos(self):

        projection = {
            "_id": 1,
            "remision": 1,
            "fRecogida": 1,
            "hRecogida": 1,
            "vEstimado": 1,
            "fLlegada": 1,
            "hLlegada": 1,
            "lote": 1,
            "fFabricacion": 1,
            "fVencimiento": 1,
            "producto": 1,
            "conductor": 1,
            "pedido": 1,
            "usuario": 1,
            "data": 1,
        }

        return list(
            self.collection.find({}, projection)
        )

    def descubrir_dimensiones(self, despachos):

        dimensiones = {}

        for despacho in despachos:

            for campo in self.ALLOWED_FIELDS:

                valor = despacho.get(campo)

                if isinstance(valor, str) and valor.strip():

                    dimensiones.setdefault(
                        campo, set()
                    ).add(valor.strip())

            data = despacho.get("data", {})

            if isinstance(data, dict):

                for campo, valor in data.items():

                    if (
                        isinstance(campo, str)
                        and campo
                        and not campo.startswith("_")
                        and isinstance(valor, str)
                        and valor.strip()
                    ):

                        dimensiones.setdefault(
                            f"data.{campo}", set()
                        ).add(valor.strip())

        return {
            campo: sorted(valores)
            for campo, valores in dimensiones.items()
        }

    def obtener_catalogo(self, despachos):

        dimensiones = self.descubrir_dimensiones(despachos)

        return [
            {
                "field": campo,
                "unique_values": len(valores),
                "examples": valores[:10],
            }
            for campo, valores in dimensiones.items()
        ]

    def generar_resumen(self, despachos):

        dimensiones = self.descubrir_dimensiones(despachos)

        return {
            "total_despachos": len(despachos),
            "dimensiones": {
                campo: {
                    "valores_unicos": len(valores),
                    "valores": valores[:100],
                }
                for campo, valores in dimensiones.items()
            },
        }

    def agrupar_despachos(
        self,
        despachos,
        dimension,
        metrica="count"
    ):

        dimensiones = self.descubrir_dimensiones(despachos)

        if dimension not in dimensiones:
            raise ValueError("Dimensión no disponible")

        if metrica != "count":
            raise ValueError("Métrica no permitida")

        contador = Counter()

        for despacho in despachos:

            if dimension.startswith("data."):

                campo = dimension.split(".", 1)[1]

                valor = despacho.get(
                    "data", {}
                ).get(campo)

            else:

                valor = despacho.get(dimension)

            if isinstance(valor, str) and valor.strip():
                contador[valor.strip()] += 1

        return [
            {
                "label": remision,
                "value": cantidad,
            }
            for remision, cantidad in contador.most_common()
        ]

    def obtener_datos_graficos(
        self,
        despachos,
        instrucciones
    ):

        graficos = []

        for instruccion in instrucciones:

            datos = self.agrupar_despachos(
                despachos,
                instruccion["dimension"],
                instruccion["metric"],
            )

            graficos.append({
                "id": instruccion["id"],
                "title": instruccion["title"],
                "description": instruccion["description"],
                "type": instruccion["type"],
                "xKey": "label",
                "series": [
                    {
                        "dataKey": "value",
                        "label": "Cantidad de despachos",
                    }
                ],
                "data": datos,
            })

        return {
            "total_despachos": len(despachos),
            "charts": graficos,
        }


class ChartServiceDespachos:

    ALLOWED_TYPES = {
        "pie",
        "donut",
        "bar",
        "horizontal_bar",
        "line",
        "stacked_bar",
        "area",
        "scatter",
    }

    MAX_CHARTS = 8

    def __init__(self, despacho_collection, provider=None):

        self.data_service = ChartDataServiceDespachos(
            despacho_collection
        )

        self.provider = provider or GeminiProvider()

    def validar_plan(self, plan, dimensiones):

        if not isinstance(plan, dict):
            raise ValueError("Plan de gráficos inválido")

        charts = plan.get("charts")

        if not isinstance(charts, list):
            raise ValueError("La lista de gráficos es inválida")

        if len(charts) > self.MAX_CHARTS:
            raise ValueError("Se excedió el máximo de gráficos")

        dimensiones_validas = {
            item["field"]
            for item in dimensiones
        }

        instrucciones = []

        for chart in charts:

            if not isinstance(chart, dict):
                raise ValueError("Configuración de gráfico inválida")

            chart_type = chart.get("type")
            dimension = chart.get("dimension")
            metric = chart.get("metric")

            title = chart.get("title")
            description = chart.get("description")

            if chart_type not in self.ALLOWED_TYPES:
                raise ValueError("Tipo de gráfico no permitido")

            if dimension not in dimensiones_validas:
                raise ValueError(
                    f"Dimensión no disponible: {dimension}"
                )

            if metric != "count":
                raise ValueError("Métrica no permitida")

            if not isinstance(title, str) or not title.strip():
                raise ValueError("Título de gráfico inválido")

            if not isinstance(description, str):
                raise ValueError("Descripción inválida")

            instrucciones.append({
                "id": str(uuid.uuid4()),
                "title": title.strip()[:100],
                "description": description.strip()[:250],
                "type": chart_type,
                "dimension": dimension,
                "metric": metric,
            })

        explanation = plan.get("explanation", "")

        if not isinstance(explanation, str):
            explanation = ""

        return {
            "explanation": explanation[:1000],
            "charts": instrucciones,
        }

    def generar_graficos(self, prompt):

        if not isinstance(prompt, str):
            raise ValueError("El prompt debe ser un texto")

        prompt = prompt.strip()

        if not prompt:
            raise ValueError("Debes escribir una solicitud")

        if len(prompt) > 2000:
            raise ValueError("El prompt supera los 2000 caracteres")

        # 1. Obtener despachos una sola vez
        despachos = self.data_service.obtener_despachos()

        if not despachos:
            return {
                "explanation": "No existen despachos para analizar.",
                "total_despachos": 0,
                "charts": [],
            }

        # 2. Descubrir dimensiones
        dimensiones = self.data_service.obtener_catalogo(
            despachos
        )

        # 3. Solicitar el plan a Gemini
        plan = self.provider.generate_chart_plan(
            prompt=prompt,
            context={
                "total_despachos": len(despachos),
                "dimensiones": dimensiones,
            }
        )

        # 4. Validar las instrucciones
        plan_validado = self.validar_plan(
            plan,
            dimensiones
        )

        # 5. Generar gráficos con datos reales
        resultado = self.data_service.obtener_datos_graficos(
            despachos,
            plan_validado["charts"]
        )

        # 6. Devolver resultado
        return {
            "explanation": plan_validado["explanation"],
            "total_despachos": resultado["total_despachos"],
            "charts": resultado["charts"],
        }
