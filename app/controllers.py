from fastapi import HTTPException
from sqlmodel import Session, select

from app.models import Campaign, CampaignCreate


class CampaignController:
    @staticmethod
    def get_all_campaigns(session: Session) -> list[Campaign]:
        """Get all campaigns from the database."""
        return session.exec(select(Campaign)).all()

    @staticmethod
    def get_campaign_by_id(session: Session, campaign_id: int) -> Campaign:
        """Get a campaign by its ID."""
        campaign = session.get(Campaign, campaign_id)
        if not campaign:
            raise HTTPException(status_code=404, detail="Campaign not found")
        return campaign

    @staticmethod
    def create_campaign(session: Session, campaign_data: CampaignCreate) -> Campaign:
        """Create a new campaign."""
        db_campaign = Campaign.model_validate(campaign_data)
        session.add(db_campaign)
        session.commit()
        session.refresh(db_campaign)
        return db_campaign

    @staticmethod
    def update_campaign(session: Session, campaign_id: int, campaign_data: CampaignCreate) -> Campaign:
        """Update an existing campaign."""
        db_campaign = session.get(Campaign, campaign_id)
        if not db_campaign:
            raise HTTPException(status_code=404, detail="Campaign not found")
        db_campaign.name = campaign_data.name
        db_campaign.due_date = campaign_data.due_date
        session.add(db_campaign)
        session.commit()
        session.refresh(db_campaign)
        return db_campaign

    @staticmethod
    def delete_campaign(session: Session, campaign_id: int) -> None:
        """Delete a campaign by its ID."""
        campaign = session.get(Campaign, campaign_id)
        if not campaign:
            raise HTTPException(status_code=404, detail="Campaign not found")
        session.delete(campaign)
        session.commit()

