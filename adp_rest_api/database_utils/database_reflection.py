from sqlalchemy import Table
from sqlalchemy.orm import declarative_base

from adp_rest_api import db

Base = declarative_base()
Base.metadata.reflect(db.engine)


table_args_dict = dict(schema="adp_beta", autoload_with=db.engine)


class AdpDetectedResults(Base):
    """
    Reflects the table that holds the Detected Results in the ADP MVP Postgres database.
    """
    __tablename__ = "adp_detected_results"
    __table_args__ = table_args_dict
    __table__ = Table(__tablename__, Base.metadata, **__table_args__)
    __mapper_args__ = {
        "primary_key": [
            __table__.c.detection_id,
            __table__.c.detection_group,
            __table__.c.date_time_utc,
            __table__.c.date_time
        ]
    }
