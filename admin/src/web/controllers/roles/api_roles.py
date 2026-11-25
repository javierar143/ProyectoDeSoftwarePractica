
"""Endpoints de la API para consultar los roles operativos."""

from flask import Blueprint, abort, jsonify

from src.core.services.usuarios import rol as rol_service
from src.core.services.roles import (
    ROL_JEFE_SERVICIO,
    ROL_SECTOR_COMEDOR,
    ROL_SERVICIO_ALIMENTACION,
    ROLES_OPERATIVOS,
)
from src.web.decorators.api import authenticate_api_request


api_roles_bp = Blueprint(
    "api_roles",
    __name__,
    url_prefix="/api/roles",
)


@api_roles_bp.before_request
def require_token():
    """Exige un token Bearer válido, excepto en las peticiones OPTIONS."""
    return authenticate_api_request()


@api_roles_bp.get("/operational")
def listar_roles_operativos():
    """Devuelve los identificadores de los tres roles operativos."""

    roles = rol_service.get_all()

    roles_por_nombre = {
        rol.nombre: rol.idRol
        for rol in roles
    }

    if not all(nombre in roles_por_nombre for nombre in ROLES_OPERATIVOS):
        abort(500, description="No se encuentran todos los roles operativos.")

    return jsonify({
        "jefeServicio": roles_por_nombre[ROL_JEFE_SERVICIO],
        "servicioAlimentacion": roles_por_nombre[ROL_SERVICIO_ALIMENTACION],
        "sectorComedor": roles_por_nombre[ROL_SECTOR_COMEDOR],
    }), 200
