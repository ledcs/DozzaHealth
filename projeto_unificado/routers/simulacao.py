import logging
from fastapi import APIRouter
from services import coppelia

router = APIRouter()
logger = logging.getLogger(__name__)

@router.post("/simulation/start")
def start_simulation():
    logger.info("Recebida solicitação para iniciar a simulação CoppeliaSim.")
    resultado = coppelia.simulationStart()
    logger.info("Resposta do CoppeliaSim: %s", resultado.get("status", "ok"))
    return resultado

@router.post("/simulation/stop")
def stop_simulation():
    return coppelia.simulationStop()

@router.post("/simulation/pause")
def pause_simulation():
    return coppelia.simulationPause()

@router.get("/simulation/state")
def get_simulation_state():
    return coppelia.simulationEstado()
