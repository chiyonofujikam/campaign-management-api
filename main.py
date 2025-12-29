from typing import Annotated

from fastapi import Depends, FastAPI

from app.controllers import CampaignController
from app.database import get_session, lifespan
from app.models import Campaign, CampaignCreate, Response
from sqlmodel import Session

SessionDep = Annotated[Session, Depends(get_session)]

app = FastAPI(
    lifespan=lifespan,
    root_path="/api/v1",
    watch_paths=["main.py"],
    reload_excludes=["*.pyc", "*.pyo", ".venv/*", ".git/*", "__pycache__/*"]
)

@app.get("/campaigns", response_model=Response[list[Campaign]])
def read_campaigns(session: SessionDep):
    campaigns = CampaignController.get_all_campaigns(session)
    return {"data": campaigns}


@app.get("/campaigns/{id}", response_model=Response[Campaign])
def read_campaign(id: int, session: SessionDep):
    campaign = CampaignController.get_campaign_by_id(session, id)
    return {"data": campaign}


@app.post("/campaigns", status_code=201, response_model=Response[Campaign])
def create_campaign(campaign: CampaignCreate, session: SessionDep):
    db_campaign = CampaignController.create_campaign(session, campaign)
    return {"data": db_campaign}


@app.put("/campaigns/{id}", response_model=Response[Campaign])
def update_campaign(id: int, campaign: CampaignCreate, session: SessionDep):
    db_campaign = CampaignController.update_campaign(session, id, campaign)
    return {"data": db_campaign}


@app.delete("/campaigns/{id}", status_code=204)
def delete_campaign(id: int, session: SessionDep):
    CampaignController.delete_campaign(session, id)
    return None
