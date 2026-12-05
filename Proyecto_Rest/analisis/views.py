
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated

from .serializers import ChartRequestSerializer
from .services.chart_service import *
from api.models import *
from rest_framework.decorators import api_view, permission_classes
from rest_framework import permissions


@permission_classes((permissions.AllowAny,))
class GenerateChartsProductosView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        serializer = ChartRequestSerializer(
            data=request.data
        )

        if not serializer.is_valid():
            return Response(
                {
                    "error": "Solicitud inválida",
                    "details": serializer.errors,
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        prompt = serializer.validated_data["prompt"]

        try:

            chart_service = ChartServiceProductos(
                producto_collection=producto_collection
            )

            resultado = chart_service.generar_graficos(
                prompt
            )

            return Response(
                resultado,
                status=status.HTTP_200_OK,
            )

        except ValueError as error:

            return Response(
                {
                    "error": str(error),
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        except Exception as error:

            # Registrar el error real en los logs del servidor.
            print(f"Error generando gráficos: {error}")

            return Response(
                {
                    "error": "No fue posible generar los gráficos.",
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )


@permission_classes((permissions.AllowAny,))
class GenerateChartsPedidosView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        serializer = ChartRequestSerializer(
            data=request.data
        )

        if not serializer.is_valid():
            return Response(
                {
                    "error": "Solicitud inválida",
                    "details": serializer.errors,
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        prompt = serializer.validated_data["prompt"]

        try:

            chart_service = ChartServicePedidos(
                pedido_collection=pedido_collection
            )

            resultado = chart_service.generar_graficos(
                prompt
            )

            return Response(
                resultado,
                status=status.HTTP_200_OK,
            )

        except ValueError as error:

            return Response(
                {
                    "error": str(error),
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        except Exception as error:

            # Registrar el error real en los logs del servidor.
            print(f"Error generando gráficos: {error}")

            return Response(
                {
                    "error": "No fue posible generar los gráficos.",
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )


@permission_classes((permissions.AllowAny,))
class GenerateChartsRecepcionesView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        serializer = ChartRequestSerializer(
            data=request.data
        )

        if not serializer.is_valid():
            return Response(
                {
                    "error": "Solicitud inválida",
                    "details": serializer.errors,
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        prompt = serializer.validated_data["prompt"]

        try:

            chart_service = ChartServiceRecepciones(
                recepcion_collection=recepcion_collection
            )

            resultado = chart_service.generar_graficos(
                prompt
            )

            return Response(
                resultado,
                status=status.HTTP_200_OK,
            )

        except ValueError as error:

            return Response(
                {
                    "error": str(error),
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        except Exception as error:

            # Registrar el error real en los logs del servidor.
            print(f"Error generando gráficos: {error}")

            return Response(
                {
                    "error": "No fue posible generar los gráficos.",
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )


@permission_classes((permissions.AllowAny,))
class GenerateChartsInventariosView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        serializer = ChartRequestSerializer(
            data=request.data
        )

        if not serializer.is_valid():
            return Response(
                {
                    "error": "Solicitud inválida",
                    "details": serializer.errors,
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        prompt = serializer.validated_data["prompt"]

        try:

            chart_service = ChartServiceInventarios(
                inventario_collection=inventario_collection
            )

            resultado = chart_service.generar_graficos(
                prompt
            )

            return Response(
                resultado,
                status=status.HTTP_200_OK,
            )

        except ValueError as error:

            return Response(
                {
                    "error": str(error),
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        except Exception as error:

            # Registrar el error real en los logs del servidor.
            print(f"Error generando gráficos: {error}")

            return Response(
                {
                    "error": "No fue posible generar los gráficos.",
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )


@permission_classes((permissions.AllowAny,))
class GenerateChartsDockingsView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        serializer = ChartRequestSerializer(
            data=request.data
        )

        if not serializer.is_valid():
            return Response(
                {
                    "error": "Solicitud inválida",
                    "details": serializer.errors,
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        prompt = serializer.validated_data["prompt"]

        try:

            chart_service = ChartServiceDockings(
                docking_collection=docking_collection
            )

            resultado = chart_service.generar_graficos(
                prompt
            )

            return Response(
                resultado,
                status=status.HTTP_200_OK,
            )

        except ValueError as error:

            return Response(
                {
                    "error": str(error),
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        except Exception as error:

            # Registrar el error real en los logs del servidor.
            print(f"Error generando gráficos: {error}")

            return Response(
                {
                    "error": "No fue posible generar los gráficos.",
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )


@permission_classes((permissions.AllowAny,))
class GenerateChartsAlistamientosView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        serializer = ChartRequestSerializer(
            data=request.data
        )

        if not serializer.is_valid():
            return Response(
                {
                    "error": "Solicitud inválida",
                    "details": serializer.errors,
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        prompt = serializer.validated_data["prompt"]

        try:

            chart_service = ChartServiceAlistamientos(
                alistamiento_collection=alistamiento_collection
            )

            resultado = chart_service.generar_graficos(
                prompt
            )

            return Response(
                resultado,
                status=status.HTTP_200_OK,
            )

        except ValueError as error:

            return Response(
                {
                    "error": str(error),
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        except Exception as error:

            # Registrar el error real en los logs del servidor.
            print(f"Error generando gráficos: {error}")

            return Response(
                {
                    "error": "No fue posible generar los gráficos.",
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )


@permission_classes((permissions.AllowAny,))
class GenerateChartsDespachosView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        serializer = ChartRequestSerializer(
            data=request.data
        )

        if not serializer.is_valid():
            return Response(
                {
                    "error": "Solicitud inválida",
                    "details": serializer.errors,
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        prompt = serializer.validated_data["prompt"]

        try:

            chart_service = ChartServiceDespachos(
                despacho_collection=despacho_collection
            )

            resultado = chart_service.generar_graficos(
                prompt
            )

            return Response(
                resultado,
                status=status.HTTP_200_OK,
            )

        except ValueError as error:

            return Response(
                {
                    "error": str(error),
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        except Exception as error:

            # Registrar el error real en los logs del servidor.
            print(f"Error generando gráficos: {error}")

            return Response(
                {
                    "error": "No fue posible generar los gráficos.",
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )
