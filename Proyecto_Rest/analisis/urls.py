
from django.urls import path

from .views import *


urlpatterns = [
    path(
        "generate/productos/",
        GenerateChartsProductosView.as_view(),
        name="generate-charts-products",
    ),

    path(
        "generate/pedidos/",
        GenerateChartsPedidosView.as_view(),
        name="generate-charts-orders",
    ),

    path(
        "generate/recepciones/",
        GenerateChartsRecepcionesView.as_view(),
        name="generate-charts-receptions",
    ),

    path(
        "generate/inventarios/",
        GenerateChartsInventariosView.as_view(),
        name="generate-charts-inventories",
    ),

    path(
        "generate/dockings/",
        GenerateChartsDockingsView.as_view(),
        name="generate-charts-dockings",
    ),

    path(
        "generate/alistamientos/",
        GenerateChartsAlistamientosView.as_view(),
        name="generate-charts-alistamientos",
    ),

    path(
        "generate/despachos/",
        GenerateChartsDespachosView.as_view(),
        name="generate-charts-dispatchs",
    ),
]
