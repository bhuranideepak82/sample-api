from pathlib import Path

from fastapi import APIRouter, Depends, HTTPException, Query

from app.models.state_population import StatePopulation
from app.repository.state_population_repository import StatePopulationRepository

router = APIRouter(prefix="/states", tags=["states"])


def get_repository() -> StatePopulationRepository:
    return StatePopulationRepository()


@router.get("", response_model=list[StatePopulation])
def list_states(repo: StatePopulationRepository = Depends(get_repository)) -> list[StatePopulation]:
    return repo.get_all()


@router.get("/count")
def state_count(repo: StatePopulationRepository = Depends(get_repository)) -> dict[str, int]:
    return {"count": repo.count()}


@router.get("/total-population")
def total_population(repo: StatePopulationRepository = Depends(get_repository)) -> dict[str, int]:
    return {"total_population": repo.get_total_population()}


@router.get("/search", response_model=list[StatePopulation])
def search_states(
    q: str = Query(..., min_length=1, description="Substring match on state name (case-insensitive)"),
    repo: StatePopulationRepository = Depends(get_repository),
) -> list[StatePopulation]:
    return repo.search_by_name_contains(q)


@router.get("/by-name/{state_name}", response_model=StatePopulation)
def get_state_by_name(
    state_name: str,
    repo: StatePopulationRepository = Depends(get_repository),
) -> StatePopulation:
    row = repo.get_by_name(state_name)
    if row is None:
        raise HTTPException(status_code=404, detail=f"State not found: {state_name}")
    return row


@router.get("/file-info")
def file_info(repo: StatePopulationRepository = Depends(get_repository)) -> dict[str, str | bool]:
    path: Path = repo.get_file_path()
    return {
        "path": str(path.resolve()),
        "exists": path.is_file(),
    }
